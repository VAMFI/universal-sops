# Universal SOPs (`universal-sops`)

**7 modular, stack-agnostic [Agent Skills](https://agentskills.io) plugins (`27` two-tier skills)** that turn primary-source domain craft into verifiable operational gates across Engineering, Product, Design, Data, Operations, Go-To-Market, and Research/Writing.

Built for **any** `SKILL.md`-compatible agent harness — **Antigravity, Claude Code, OpenAI Codex CLI, Cursor, Windsurf, Gemini CLI, and GitHub Copilot** — with zero always-on rule bloat and zero vendor or tech-stack lock-in.

> **Core thesis:** Modern reasoning models do not fail because they lack generic "think step by step" prompts. They fail when they skip domain gates — shipping an A/B test on Sample Ratio Mismatch, rolling back a UI over Simpson's Paradox, rewriting a monolith without a measured bottleneck, or declaring code "done" without running post-edit verification.

---

## Key Evaluation Highlights

- **100% Structural & Discovery Compliance:** `7/7` plugins and `27/27` two-tier skills pass automated schema, progressive-disclosure, negative-trigger, and live Antigravity `GetAllPlugins` RPC checks (`0` errors, `0` always-on `rules/`).
- **100% Trigger-Routing Accuracy (`30/30`):** Evaluated against all `27` skill frontmatter descriptions across implicit positive prompts, cross-domain boundaries, and negative controls (`0` false positives).
- **6/6 Blind Behavioral Wins (`24/24` Domain Gates Passed):** On 6 trap-laden cross-functional scenarios graded blindly by a fresh-context reviewer, `With-Skill` won `6/6` and passed **`24/24` domain gates** (avg Process Rigor `9.8/10`) vs. No-Skill Baseline (`10 PASS / 11 PARTIAL / 3 FAIL`, avg Process Rigor `6.0/10`).

See [docs/EVALUATION.md](./docs/EVALUATION.md) and [eval/results/blind_scorecard.md](./eval/results/blind_scorecard.md).

---

## Plugin & Skill Catalog (7 Packs, 27 Two-Tier Skills)

| Plugin Pack | Skills | Core Domain Standards Distilled | Docs |
| :--- | :---: | :--- | :--- |
| **Engineering** (`engineering-sops`) | 6 | `sdlc-spec-design`, `sdlc-implement`, `sdlc-debug`, `sdlc-refactor`, `sdlc-review`, `sdlc-verify-ship` | [README](./plugins/engineering-sops/README.md) |
| **Product** (`product-sops`) | 5 | `pm-problem-discovery`, `pm-prd-brief`, `pm-prioritization-tradeoff`, `pm-experiment-design`, `pm-launch-readiness` | [README](./plugins/product-sops/README.md) |
| **Design & UX** (`design-sops`) | 4 | `ux-flow-audit`, `ux-research-synthesis`, `ux-critique`, `ux-copy-audit` | [README](./plugins/design-sops/README.md) |
| **Data & Analytics** (`data-sops`) | 3 | `data-analysis-brief`, `data-metric-spec`, `data-anomaly-triage` | [README](./plugins/data-sops/README.md) |
| **Operations & Leadership** (`ops-sops`) | 4 | `ops-decision-memo`, `ops-premortem-plan`, `ops-incident-postmortem`, `ops-status-brief` | [README](./plugins/ops-sops/README.md) |
| **Go-To-Market** (`gtm-sops`) | 3 | `gtm-positioning-brief`, `gtm-feedback-triage`, `gtm-release-comms` | [README](./plugins/gtm-sops/README.md) |
| **Thinking & Synthesis** (`thinking-sops`) | 2 | `research-synthesis`, `writing-clarity-edit` | [README](./plugins/thinking-sops/README.md) |

---

## Why Two-Tier Operational SOPs?

1. **Operational Gates > Chain-of-Thought Scripts:** Scripting internal monologue (*"first think carefully about X..."*) burns tokens and makes agents brittle. Encoding falsifiable **Preconditions -> Workflow -> Verification Gate -> Failure Modes** forces concrete checks without micromanaging reasoning.
2. **Progressive Disclosure (`SKILL.md` + `references/`):** Each `SKILL.md` stays crisp (`57–64` lines, `<= 30` directives) inside the empirical `IFScale` sweet spot; deep rubrics, formulas, severity tables, and templates live in `./references/*.md` and load only on demand.
3. **Zero Standing-Rule Bloat:** None of the 7 plugins ship always-on `rules/AGENTS.md` files, avoiding the ETH Zurich *"too-obedient anchoring trap"* where irrelevant standing rules inflate cost and lower task success.
4. **Sharp Negative Triggers:** Every `SKILL.md` `description` specifies both *when to use* and *when NOT to use* (naming adjacent skills), eliminating routing collisions across 27 skills.

Read the full rationale and primary-source bibliography in [docs/WHY.md](./docs/WHY.md) and [docs/RESEARCH.md](./docs/RESEARCH.md).

---

## 30-Second Quick Start

Clone the repository once:

```bash
git clone https://github.com/VAMFI/universal-sops.git
```

Install by harness (see [docs/HOW-TO-USE.md](./docs/HOW-TO-USE.md) for all harnesses, project overrides, and multi-skill workflows):

- **Antigravity (Global Toggleable Plugins):**
  ```bash
  mkdir -p ~/.gemini/config/plugins
  cp -R universal-sops/plugins/* ~/.gemini/config/plugins/
  ```
- **Claude Code (Global or Per-Repo Skills):**
  ```bash
  mkdir -p ~/.claude/skills
  cp -R universal-sops/plugins/*/skills/* ~/.claude/skills/
  ```
- **OpenAI Codex CLI / Gemini CLI / Cursor / Windsurf / Copilot (Repo-Scoped `.agents/skills/`):**
  ```bash
  mkdir -p .agents/skills
  cp -R universal-sops/plugins/engineering-sops/skills/* .agents/skills/
  cp -R universal-sops/plugins/product-sops/skills/* .agents/skills/
  ```

---

## Documentation & License

- [Why SOP Gates Beat Prompt Bloat](./docs/WHY.md)
- [Primary-Source Research & Domain Distillation](./docs/RESEARCH.md)
- [Two-Tier Skill Architecture & Authoring Spec](./docs/ARCHITECTURE.md)
- [Installation, Customization & End-to-End Workflows](./docs/HOW-TO-USE.md)
- [Evaluation Methodology & Benchmark Results](./docs/EVALUATION.md)
- [MIT License](./LICENSE)
