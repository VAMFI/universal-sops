# How to Install & Use `universal-sops`

Every skill is standard `SKILL.md` + `references/` markdown with zero external runtime dependencies. Install all 7 packs, pick only the packs relevant to your role, or copy individual skills into a project repository.

---

## 1. Installation by Agent Harness

Clone the repo first:

```bash
git clone https://github.com/VAMFI/universal-sops.git
```

### Google Antigravity (Global Plugins — Recommended)
Installing into `~/.gemini/config/plugins/` makes all 7 packs globally available across workspaces and toggleable individually in the **Customizations** UI:

```bash
mkdir -p ~/.gemini/config/plugins
cp -R universal-sops/plugins/* ~/.gemini/config/plugins/
```

To install only specific packs (e.g., Engineering + Product):

```bash
cp -R universal-sops/plugins/engineering-sops universal-sops/plugins/product-sops ~/.gemini/config/plugins/
```

### Workspace-Scoped (Antigravity, Codex CLI, Gemini CLI, Cursor, Windsurf, Copilot)
Share specific SOPs with your team by copying them into `.agents/skills/` at the root of a repository and committing them to git. Workspace skills automatically take precedence over global skills of the same name:

```bash
mkdir -p .agents/skills
cp -R universal-sops/plugins/engineering-sops/skills/* .agents/skills/
cp -R universal-sops/plugins/product-sops/skills/* .agents/skills/
```

### Claude Code
Copy skill folders into global `~/.claude/skills/` or project `.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -R universal-sops/plugins/*/skills/* ~/.claude/skills/
```

### OpenAI Codex CLI (Global)
Copy skill folders into `~/.agents/skills/` (or `~/.codex/skills/` depending on your Codex setup) or symlink/copy per repository into `.agents/skills/`.

---

## 2. How Agents Use Them

1. **Implicit Auto-Triggering (Normal Usage):** Just describe your real task naturally — e.g., *"Audit this billing flow spec for edge cases"* or *"Help us rank these 4 Q3 bets."* The harness reads the `SKILL.md` frontmatter descriptions, activates the matching SOP, and pulls in its `references/` sheet when needed.
2. **Explicit Invocation:** Name the skill directly when you want a specific gate enforced — e.g., *"Use `ops-decision-memo` to evaluate migrating from Rails to Go microservices"* or *"Run `sdlc-verify-ship` before I open this PR."*

---

## 3. Recommended End-to-End Workflows (Composing Skills)

### Building & Launching a New Product Feature
1. `pm-problem-discovery` — Frame user outcome, audit 4 risks, test riskiest assumptions.
2. `pm-prd-brief` — Lock scope, non-goals, user flows, primary + guardrail metrics.
3. `ux-flow-audit` -> `ux-copy-audit` — Catch all 9 non-happy states and clarify UI/error copy.
4. `sdlc-spec-design` — Design APIs, schemas, concurrency/idempotency, and rollback plan.
5. `sdlc-implement` -> `sdlc-review` -> `sdlc-verify-ship` — Build in verified slices, review diff, verify post-edit.
6. `pm-launch-readiness` -> `gtm-release-comms` — Gate telemetry/kill-switches/support and ship customer + sales/support comms.

### Investigating a Production Incident or Metric Drop
- **Application crash/bug:** `sdlc-debug` (repro -> root cause -> regression test) -> `ops-incident-postmortem` (blameless UTC timeline + Prevent/Detect/Mitigate actions).
- **Sudden KPI drop on dashboard:** `data-anomaly-triage` (BI -> blast radius -> tracking -> ETL -> mix shift -> release) -> `data-analysis-brief` (segmented proof, Simpson's Paradox check).

### High-Stakes Strategy, Research & Executive Writing
- `research-synthesis` (evaluate conflicting sources) -> `ops-decision-memo` (compare `>=3` options incl. status quo + reversibility) -> `ops-premortem-plan` (tripwires before kickoff) -> `writing-clarity-edit` (tighten into BLUF/Minto Pyramid).
