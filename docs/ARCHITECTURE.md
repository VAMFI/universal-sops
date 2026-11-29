# Architecture & Authoring Specification

`universal-sops` implements the portable [Agent Skills (`agentskills.io`)](https://agentskills.io) two-tier architecture packaged into role-scoped plugins.

---

## 1. Repository Layout

```text
universal-sops/
├── LICENSE                         # MIT
├── README.md
├── docs/                           # WHY, RESEARCH, ARCHITECTURE, HOW-TO-USE, EVALUATION
├── eval/                           # Portable validator + routing & behavioral test suites
└── plugins/
    ├── engineering-sops/           # 6 skills
    ├── product-sops/               # 5 skills
    ├── design-sops/                # 4 skills
    ├── data-sops/                  # 3 skills
    ├── ops-sops/                   # 4 skills
    ├── gtm-sops/                   # 3 skills
    └── thinking-sops/              # 2 skills
```

Each plugin bundle follows:

```text
plugins/<pack-name>/
├── plugin.json                     # Manifest (name, displayName, version, description, author, homepage, repository, suggestedPrompts)
├── README.md                       # Human-facing catalog (not injected into agent prompts)
└── skills/
    └── <skill-name>/
        ├── SKILL.md                # Tier 2: Lean core SOP + gates (57-64 lines)
        └── references/
            └── <guide>.md          # Tier 3: Deep rubrics, formulas, templates (35-65 lines)
```

**Intentional constraints enforced by `eval/validate_sops.py`:**
- **No `rules/AGENTS.md`** inside any SOP plugin (zero always-on prompt tax).
- **No `README.md`** inside `skills/<skill-name>/` (per `agentskills.io` hygiene).
- **No `plugin.json` unknown top-level fields** (compatible with Antigravity schema validation).

---

## 2. Three-Stage Progressive Disclosure

1. **Startup Discovery (Light):** Harnesses read *only* `name` and `description` from each `SKILL.md` frontmatter (~80–120 tokens/skill).
2. **Skill Activation (On Demand):** When a task matches the trigger description, the agent loads the full `SKILL.md` (`57–64` lines) into context.
3. **Reference Deep-Dive (Conditional):** Under `## Load On Demand`, `SKILL.md` links one level deep (`./references/<guide>.md`) with explicit guidance on *when* to open the reference sheet.

---

## 3. Standard `SKILL.md` Anatomy

Every `SKILL.md` uses identical structural discipline:

1. **YAML Frontmatter (`name`, `description`, `license`, `metadata`):**
   - `name`: Lowercase kebab-case (`<= 64` chars), matching the parent folder name identically.
   - `description`: Third-person / imperative summary (`<= 1024` chars) containing concrete domain keywords, explicit **`Use when ...`** triggers, and explicit **`Do not use ...`** negative triggers naming adjacent skills.
2. **Title + 1-Line Mission Statement**
3. **`## Preconditions`** — Required inputs or missing-context flagging rules.
4. **`## Workflow`** — `4–7` numbered, action-oriented steps with decision checkpoints.
5. **`## Load On Demand`** — Single-level relative link to `./references/*.md`.
6. **`## Verification Gate (Definition of Done)`** — `4–5` falsifiable checkboxes required before completion.
7. **`## Failure Modes to Avoid`** — `4` domain-specific traps observed in real-world practice.

---

## 4. Extending or Customizing Skills

To add a new skill to an existing pack or fork one for your team:
1. Keep `SKILL.md` between **45 and 100 lines** (`<= 30` discrete directives).
2. Write sharp **positive AND negative triggers** in `description` so the new skill does not hijack adjacent workflows.
3. Put checklists, scoring matrices, SQL patterns, or templates into a single `./references/<topic>.md` file (`>= 35` lines).
4. Add positive, boundary, and negative-control prompts to `eval/routing_cases.json` and run `python3 eval/validate_sops.py` before committing.
