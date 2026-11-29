# Product SOPs

Universal, stack-agnostic product management SOPs packaged as two-tier progressive-disclosure skills (`SKILL.md` + `references/`).

## Skills Included

| Skill | Purpose | When to Use |
| :--- | :--- | :--- |
| `pm-problem-discovery` | Problem framing & assumption testing | Exploring messy problem spaces, evaluating new opportunities, validating user value |
| `pm-prd-brief` | Evidence-backed product specs | Translating validated opportunities into scope, flows, non-goals, and metrics |
| `pm-prioritization-tradeoff` | Opportunity-cost prioritization | Ranking roadmap candidates, cutting scope, or weighing competing investments |
| `pm-experiment-design` | Rigorous A/B & controlled experiment plans | Designing or auditing online experiments, power, SRM, and ship/kill rules |
| `pm-launch-readiness` | Cross-functional go-live gate | Preparing rollout, telemetry QA, kill-switches, support/docs, and post-launch review |

## Design Principles

- **Two-tier progressive disclosure:** Lean `SKILL.md` workflows load on demand; deep rubrics, checklists, and statistical traps live in `references/`.
- **Zero standing-rule bloat:** No always-on `rules/AGENTS.md` files.
- **Evidence over theater:** Separates observed signals from assumptions and pairs every goal with guardrail metrics.

## Adapting per Repository

Copy any directory from `skills/<skill-name>/` into `<repo>/.agents/skills/<skill-name>/` to customize and version-control it for a specific project.
