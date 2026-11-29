#!/usr/bin/env python3
"""Portable structural + optional Antigravity RPC validator for Universal SOPs."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ALLOWED_PLUGIN_FIELDS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}

EXPECTED_PLUGINS = {
    "engineering-sops": [
        "sdlc-debug",
        "sdlc-implement",
        "sdlc-refactor",
        "sdlc-review",
        "sdlc-spec-design",
        "sdlc-verify-ship",
    ],
    "product-sops": [
        "pm-problem-discovery",
        "pm-prd-brief",
        "pm-prioritization-tradeoff",
        "pm-experiment-design",
        "pm-launch-readiness",
    ],
    "design-sops": [
        "ux-flow-audit",
        "ux-research-synthesis",
        "ux-critique",
        "ux-copy-audit",
    ],
    "data-sops": [
        "data-analysis-brief",
        "data-metric-spec",
        "data-anomaly-triage",
    ],
    "ops-sops": [
        "ops-decision-memo",
        "ops-premortem-plan",
        "ops-incident-postmortem",
        "ops-status-brief",
    ],
    "gtm-sops": [
        "gtm-positioning-brief",
        "gtm-feedback-triage",
        "gtm-release-comms",
    ],
    "thinking-sops": [
        "research-synthesis",
        "writing-clarity-edit",
    ],
}

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("Missing opening YAML frontmatter delimiter '---'")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError("Missing closing YAML frontmatter delimiter '---'")

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])
    data: dict[str, str] = {}
    i = 0
    while i < len(fm_lines):
        line = fm_lines[i]
        if not line.strip() or line.startswith(" ") or line.startswith("\t"):
            i += 1
            continue
        if ":" not in line:
            i += 1
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in (">-", ">", "|", "|-"):
            collected = []
            i += 1
            while i < len(fm_lines) and (
                fm_lines[i].startswith("  ") or fm_lines[i].strip() == ""
            ):
                if fm_lines[i].strip():
                    collected.append(fm_lines[i].strip())
                i += 1
            data[key] = " ".join(collected)
            continue
        data[key] = val.strip("\"'")
        i += 1
    return data, body


def validate_filesystem(plugins_root: Path) -> tuple[list[str], int]:
    errors: list[str] = []
    skill_count = 0

    for plugin_name, expected_skills in EXPECTED_PLUGINS.items():
        pdir = plugins_root / plugin_name
        if not pdir.is_dir():
            errors.append(f"Missing plugin dir: {pdir}")
            continue

        manifest_path = pdir / "plugin.json"
        if not manifest_path.is_file():
            errors.append(f"Missing plugin.json: {manifest_path}")
        else:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            unknown = set(manifest.keys()) - ALLOWED_PLUGIN_FIELDS
            if unknown:
                errors.append(f"{plugin_name}/plugin.json has unknown fields: {sorted(unknown)}")
            if manifest.get("name") != plugin_name:
                errors.append(f"{plugin_name}/plugin.json name mismatch: {manifest.get('name')}")

        if (pdir / "rules").exists():
            errors.append(f"{plugin_name} has unexpected rules/ dir (standing-rule bloat)")

        skills_dir = pdir / "skills"
        actual_skills = (
            sorted(d.name for d in skills_dir.iterdir() if d.is_dir())
            if skills_dir.is_dir()
            else []
        )
        if actual_skills != sorted(expected_skills):
            errors.append(
                f"{plugin_name} skill mismatch: actual={actual_skills}, expected={sorted(expected_skills)}"
            )

        for skill_name in expected_skills:
            skill_count += 1
            sdir = skills_dir / skill_name
            skill_md = sdir / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"Missing SKILL.md: {skill_md}")
                continue
            if (sdir / "README.md").exists():
                errors.append(f"Forbidden README.md inside skill dir: {sdir}")

            text = skill_md.read_text(encoding="utf-8")
            line_count = len(text.splitlines())
            try:
                fm, body = parse_frontmatter(text)
            except ValueError as exc:
                errors.append(f"{skill_md}: {exc}")
                continue

            fm_name = fm.get("name", "")
            desc = fm.get("description", "")
            if fm_name != skill_name:
                errors.append(f"{skill_md}: frontmatter name '{fm_name}' != dir '{skill_name}'")
            if not NAME_RE.match(fm_name) or len(fm_name) > 64:
                errors.append(f"{skill_md}: invalid name '{fm_name}'")
            if not desc or len(desc) > 1024:
                errors.append(f"{skill_md}: description length invalid ({len(desc)})")
            if "do not use" not in desc.lower() and "don't use" not in desc.lower():
                errors.append(f"{skill_md}: description missing negative trigger ('Do not use...')")
            if not (45 <= line_count <= 100):
                errors.append(f"{skill_md}: line count {line_count} outside 45-100 range")
            if "## Load On Demand" not in body:
                errors.append(f"{skill_md}: missing '## Load On Demand'")
            if "## Verification Gate" not in body:
                errors.append(f"{skill_md}: missing '## Verification Gate'")
            if "## Failure Modes to Avoid" not in body:
                errors.append(f"{skill_md}: missing '## Failure Modes to Avoid'")

            ref_links = re.findall(r"\(\./references/([a-z0-9\-]+\.md)\)", body)
            if not ref_links:
                errors.append(f"{skill_md}: missing ./references/*.md link")
            for ref_file in ref_links:
                ref_path = sdir / "references" / ref_file
                if not ref_path.is_file():
                    errors.append(f"{skill_md}: broken reference link {ref_path}")
                else:
                    ref_lines = len(ref_path.read_text(encoding="utf-8").splitlines())
                    if ref_lines < 35:
                        errors.append(f"{ref_path}: reference too thin ({ref_lines} lines)")

    return errors, skill_count


def validate_rpc() -> list[str]:
    errors: list[str] = []
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "localhost:5387")
    token = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "")
    url = f"http://{addr}/exa.language_server_pb.LanguageServerService/GetAllPlugins"
    req = urllib.request.Request(
        url,
        data=json.dumps({}).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-codeium-csrf-token": token,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    by_name = {p.get("name"): p for p in payload.get("plugins", [])}
    seen_sop_skills: dict[str, str] = {}

    for plugin_name, expected_skills in EXPECTED_PLUGINS.items():
        if plugin_name not in by_name:
            errors.append(f"RPC GetAllPlugins did not discover '{plugin_name}'")
            continue
        p = by_name[plugin_name]
        dir_name = p.get("path", "").rstrip("/").split("/")[-1]
        if dir_name != plugin_name:
            errors.append(f"RPC {plugin_name}: dir='{dir_name}' mismatch")
        if p.get("disabled", False):
            errors.append(f"RPC {plugin_name}: disabled=True")
        if not p.get("isGlobal", False):
            errors.append(f"RPC {plugin_name}: isGlobal=False")
        if p.get("rules"):
            errors.append(f"RPC {plugin_name}: non-empty rules={p.get('rules')}")
        rpc_skills = sorted(s.get("name") for s in p.get("skills", []))
        if rpc_skills != sorted(expected_skills):
            errors.append(
                f"RPC {plugin_name}: skills={rpc_skills}, expected={sorted(expected_skills)}"
            )
        for sk in rpc_skills:
            if sk in seen_sop_skills:
                errors.append(
                    f"Duplicate SOP skill '{sk}' in {seen_sop_skills[sk]} and {plugin_name}"
                )
            seen_sop_skills[sk] = plugin_name

    return errors


def main() -> int:
    default_root = Path(__file__).resolve().parent.parent / "plugins"
    parser = argparse.ArgumentParser(description="Validate Universal SOP plugins & skills.")
    parser.add_argument(
        "--root",
        type=Path,
        default=default_root,
        help="Path to directory containing the 7 SOP plugin directories.",
    )
    parser.add_argument(
        "--rpc",
        action="store_true",
        help="Also verify live Antigravity GetAllPlugins RPC discovery.",
    )
    args = parser.parse_args()

    fs_errors, skill_count = validate_filesystem(args.root)
    rpc_errors = validate_rpc() if args.rpc else []
    all_errors = fs_errors + rpc_errors

    print(f"Plugins checked: {len(EXPECTED_PLUGINS)}")
    print(f"Skills checked: {skill_count}")
    print(f"Filesystem errors: {len(fs_errors)}")
    if args.rpc:
        print(f"RPC discovery errors: {len(rpc_errors)}")

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}")
        return 1

    print("ALL LAYER 1 CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
