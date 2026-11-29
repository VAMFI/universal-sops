# Engineering SOPs

A universal, stack-agnostic software engineering SOP pack packaged as two-tier progressive-disclosure skills (`SKILL.md` + `references/`).

## Skills Included

| Skill | Purpose | When to Use |
| :--- | :--- | :--- |
| `sdlc-spec-design` | Technical specification & architecture | Non-trivial features, new APIs/schemas/contracts, or ambiguous requirements |
| `sdlc-implement` | Vertical-slice implementation | Building new features, endpoints, modules, UI flows, or behavioral changes |
| `sdlc-debug` | Root-cause debugging & regression locking | Investigating bugs, test failures, regressions, crashes, or flaky behavior |
| `sdlc-refactor` | Behavior-preserving restructuring | Simplifying, extracting, renaming, or reducing complexity without changing behavior |
| `sdlc-review` | Structured code & design review | Reviewing PRs, branch diffs, commit ranges, specs, or completed deliverables |
| `sdlc-verify-ship` | Final verification & ship readiness | Pre-merge, pre-PR, or pre-release checks before declaring work complete |

## Design Philosophy

- **Two-tier progressive disclosure:** Lean `SKILL.md` workflows load on demand; deeper checklists, rubrics, and debugging playbooks live in `references/`.
- **Operational gates over Chain-of-Thought scripts:** Each skill specifies concrete actions, decision checkpoints, verifiable exit criteria, and failure modes to avoid—not scripted internal monologue.
- **Zero standing-rule bloat:** This plugin intentionally ships no always-on `rules/AGENTS.md`. Only the skill matching the active task is loaded into context.
- **Universal & stack-agnostic:** Every skill instructs the agent to discover the repository's own build, test, lint, and style conventions rather than assuming a specific language, framework, or external plugin.

## Customizing or Sharing per Project

To adapt any workflow for a specific repository and check it into version control, copy the desired skill directory into `.agents/skills/<skill-name>/` at the root of that repository. Workspace skills override global plugin skills of the same name.
