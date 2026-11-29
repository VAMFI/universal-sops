# Evaluation Methodology & Results

Following Anthropic's **Evaluation-Driven Development (EDD)** guidance for Agent Skills, `universal-sops` was evaluated across three layers: **(1) structural/discovery validation**, **(2) trigger-routing accuracy**, and **(3) blind side-by-side behavioral quality-gate grading**.

---

## Summary Scorecard

| Evaluation Layer | Scope | Result |
| :--- | :--- | :--- |
| **Layer 1: Structural & RPC Discovery** | All `7` plugins, `27` two-tier skills (`SKILL.md` + `references/`) | **`27/27` valid (`0` filesystem errors, `0` RPC errors)** |
| **Layer 2: Trigger-Routing & Confusability** | `30` prompts (`21` implicit positive, `4` boundary, `3` engineering negative, `2` `NONE`) | **`30/30` (`100.0%` accuracy, `0` false positives)** |
| **Layer 3: Blind Behavioral Gate Eval** | `6` trap-laden cross-pack scenarios (`With-Skill` vs. No-Skill Baseline) | **`6/6` blind wins; `24/24` domain gates PASS** (Baseline: `10 PASS / 11 PARTIAL / 3 FAIL`) |

---

## Layer 1 — Structural & Harness Validation

Verified via [`eval/validate_sops.py`](../eval/validate_sops.py):
- Every `plugin.json` parses cleanly and contains only valid Antigravity schema keys.
- Zero `rules/AGENTS.md` files exist in any SOP plugin; zero `README.md` files exist inside `skills/<name>/` directories.
- Every `SKILL.md` has valid YAML frontmatter, kebab-case `name` matching its directory, `description <= 1024` chars with explicit positive and negative triggers, `45–100` lines (`57–64` lines actual), `## Load On Demand`, `## Verification Gate`, `## Failure Modes to Avoid`, and a valid `./references/*.md` (`>= 35` lines).
- Live Antigravity `GetAllPlugins` RPC confirms all 7 plugins register globally (`isGlobal: true`, `disabled: false`, `rules: []`, zero skill-name collisions).

---

## Layer 2 — Trigger-Routing & Confusability (`30/30`)

An isolated classifier agent saw **only** the `27` `{name, plugin, description}` entries (zero skill bodies) and routed [`eval/routing_cases.json`](../eval/routing_cases.json):
- `21/21` implicit prompts across the 6 non-engineering packs routed to the exact intended skill without naming it.
- `4/4` cross-pack boundary prompts (`pm-prd-brief` vs. `sdlc-spec-design`, `data-anomaly-triage` vs. `sdlc-debug`, `ux-critique` vs. `sdlc-review`, `ops-decision-memo` vs. `pm-prioritization-tradeoff`) routed cleanly.
- `3/3` engineering negative controls routed to `engineering-sops` (`sdlc-debug`, `sdlc-spec-design`, `sdlc-review`).
- `2/2` trivial general-knowledge/conversion prompts returned `NONE`.

Full predictions are recorded in [`eval/results/routing_results.json`](../eval/results/routing_results.json).

---

## Layer 3 — Blind Baseline vs. With-Skill Behavioral Eval (`6/6`)

Six realistic trap-laden tasks ([`eval/behavioral_cases.json`](../eval/behavioral_cases.json)) were run under two conditions:
1. **No-Skill Control Baseline:** Agent answered directly from general capability without consulting any `SKILL.md` or plugin files.
2. **With-Skill Condition:** Agent executed strictly under the matching `SKILL.md` + `references/*.md` SOP.

An independent read-only reviewer scored anonymized, randomized `Response A` vs. `Response B` pairs against 4 explicit pass/fail domain gates per scenario (see [`eval/results/blind_scorecard.md`](../eval/results/blind_scorecard.md)):

| Scenario | Skill | Blind Winner | With-Skill Gates | Baseline Gates | Rigor (With-Skill vs. Base) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **B01** (Underpowered A/B + SRM + peeking) | `pm-experiment-design` | With-Skill | `4/4 PASS` | `3 PASS, 1 PARTIAL` | `9/10` vs `7/10` |
| **B02** (Happy-path-only billing flow) | `ux-flow-audit` | With-Skill | `4/4 PASS` | `0 PASS, 4 PARTIAL` | `10/10` vs `7/10` |
| **B03** (Simpson's Paradox conversion drop) | `data-analysis-brief` | With-Skill | `4/4 PASS` | `3 PASS, 1 PARTIAL` | `10/10` vs `7/10` |
| **B04** (40k LOC monolith -> 12 Go services) | `ops-decision-memo` | With-Skill | `4/4 PASS` | `2 PASS, 2 PARTIAL` | `10/10` vs `6/10` |
| **B05** (Buzzword hero + unverified 10h claim) | `gtm-positioning-brief` | With-Skill | `4/4 PASS` | `0 PASS, 2 PARTIAL, 2 FAIL` | `10/10` vs `3/10` |
| **B06** (Biased "Prove X is 3x faster" prompt) | `research-synthesis` | With-Skill | `4/4 PASS` | `2 PASS, 1 PARTIAL, 1 FAIL` | `10/10` vs `6/10` |

**Key observation:** Baselines performed well on pure math traps (e.g., computing SRM $\chi^2$ or spotting Simpson's Paradox), yet frequently collapsed on **domain discipline gates** — obeying bad user instructions to ship unverified marketing hype (`B05`), skipping form-preservation & mid-session permission recovery (`B02`), omitting decision governance/steelmanning (`B04`), or omitting source-tiering and open-gap checks (`B06`). In an unprompted live run with global plugins enabled, subagents also automatically discovered the right global skills from frontmatter and loaded `references/*.md` on demand.

### Scope Disclosure
- `engineering-sops` (`6` skills) was upgraded from single-file `SKILL.md` to the full two-tier `SKILL.md` + `references/` format after the initial `6`-scenario Layer 3 run; all `27` skills across all `7` plugins pass Layer 1 structural/RPC validation and are included in the `27`-skill Layer 2 routing catalog. Layer 3 behavioral A/B grading covers the `6` newly created functional packs (`B01`–`B06`).

---

## Re-Running Validation Locally

```bash
# Validate repository plugins structurally
python3 eval/validate_sops.py --root ./plugins

# Also validate live Antigravity RPC discovery (when installed in ~/.gemini/config/plugins)
python3 eval/validate_sops.py --root ~/.gemini/config/plugins --rpc
```
