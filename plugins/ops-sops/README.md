# Operations & Leadership SOPs

Universal execution, decision-making, reliability, and leadership communication SOPs packaged as two-tier progressive-disclosure skills (`SKILL.md` + `references/`).

## Skills Included

| Skill | Purpose | When to Use |
| :--- | :--- | :--- |
| `ops-decision-memo` | Narrative RFC / decision memo | Strategic, architectural, vendor, or organizational choices needing alignment |
| `ops-premortem-plan` | Prospective-hindsight risk plan | Kicking off major projects to surface failure modes, tripwires, and mitigations |
| `ops-incident-postmortem` | Blameless SRE postmortem | Reviewing outages or operational failures for systemic root causes and fixes |
| `ops-status-brief` | BLUF executive status update | Reporting Red/Yellow/Green health, blockers, and decisions needed |

## Design Principles

- **Two-tier progressive disclosure:** Lean `SKILL.md` workflows load on demand; Amazon/Google SRE/Gary Klein frameworks live in `references/`.
- **Zero standing-rule bloat:** No always-on `rules/AGENTS.md` files.
- **Accountability without theater:** Separates reversible vs. irreversible bets, systemic causes vs. blame, and outcomes vs. busywork.

## Adapting per Repository

Copy any directory from `skills/<skill-name>/` into `<repo>/.agents/skills/<skill-name>/` to customize and version-control it for a specific project.
