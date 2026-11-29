# Data & Analytics SOPs

Universal analytics engineering and data-analysis SOPs packaged as two-tier progressive-disclosure skills (`SKILL.md` + `references/`).

## Skills Included

| Skill | Purpose | When to Use |
| :--- | :--- | :--- |
| `data-analysis-brief` | Rigorous exploratory & SQL analysis | Answering business questions with data, auditing queries, avoiding statistical traps |
| `data-metric-spec` | Formal KPI contract specification | Defining reusable metrics with exact formulas, grain, lineage, SLA, and guardrails |
| `data-anomaly-triage` | Ordered KPI spike/drop diagnosis | Investigating sudden metric anomalies across BI, tracking, ETL, mix shift, and releases |

## Design Principles

- **Two-tier progressive disclosure:** Lean `SKILL.md` workflows load on demand; SQL QA checklists, statistical traps, and diagnostic trees live in `references/`.
- **Zero standing-rule bloat:** No always-on `rules/AGENTS.md` files.
- **Data integrity before storytelling:** Forces grain checks, segmented slices, and caveat disclosure before drawing conclusions.

## Adapting per Repository

Copy any directory from `skills/<skill-name>/` into `<repo>/.agents/skills/<skill-name>/` to customize and version-control it for a specific project.
