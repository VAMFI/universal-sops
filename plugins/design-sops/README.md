# Design & UX SOPs

Universal UX, research synthesis, and product design SOPs packaged as two-tier progressive-disclosure skills (`SKILL.md` + `references/`).

## Skills Included

| Skill | Purpose | When to Use |
| :--- | :--- | :--- |
| `ux-flow-audit` | Journey & state-completeness audit | Checking flows for empty, loading, error, offline, permission, and dead-end gaps |
| `ux-research-synthesis` | Unbiased qualitative synthesis | Turning interviews, usability tests, or feedback into grounded insights |
| `ux-critique` | Heuristic & accessibility critique | Auditing screens or prototypes via NN/g 10 heuristics + WCAG 2.2 AA basics |
| `ux-copy-audit` | UI microcopy & error clarity | Reviewing labels, empty states, CTAs, destructive confirmations, and error text |

## Design Principles

- **Two-tier progressive disclosure:** Lean `SKILL.md` workflows load on demand; state matrices, severity rubrics, and bias checklists live in `references/`.
- **Zero standing-rule bloat:** No always-on `rules/AGENTS.md` files.
- **Evidence & completeness over opinion:** Separates objective usability/accessibility defects from subjective aesthetic preference.

## Adapting per Repository

Copy any directory from `skills/<skill-name>/` into `<repo>/.agents/skills/<skill-name>/` to customize and version-control it for a specific project.
