# Why Operational SOP Gates Work (and Where Prompts Fail)

Modern frontier models do not usually fail on knowledge work because they lack intelligence or domain facts. They fail on **process discipline**: skipping reproduction before patching code, jumping to solutions before framing problems, celebrating blended conversion lifts without checking segment mix, or shipping flattering AI prose instead of checking disconfirming evidence.

`universal-sops` addresses this by encoding domain craft into **lean, on-demand operational SOPs with falsifiable exit gates** rather than monolithic system prompts or scripted Chain-of-Thought templates.

---

## 1. Operational Gates vs. Chain-of-Thought (CoT) Scripting

| Approach | How It Works | Outcome |
| :--- | :--- | :--- |
| **Scripted CoT** *(Anti-Pattern)* | *"First think step by step about the problem, then reflect on whether you missed anything..."* | Burns context tokens, adds boilerplate rituals, and still allows models to rationalize skipping hard checks. |
| **Operational SOP Gates** *(Used Here)* | **Preconditions -> Ordered Actions -> Falsifiable Verification Gate -> Domain Failure Modes** | Leaves internal reasoning flexible while enforcing non-negotiable domain invariants (e.g., *"Check SRM via chi-square before reading lift"* or *"Never wipe form input on error"*). |

Because gates are **observable in the output and tool trace**, both humans and automated/fresh-context reviewers can verify whether a skill was actually honored.

---

## 2. Why Non-Engineering Teams Need Gates Even More Than Engineers

Software engineering has deterministic safety nets: compilers, linters, typecheckers, and unit tests fail loudly when an agent hallucinates an API or breaks an invariant.

**Product, Design, Data, Operations, and GTM have no compiler.** An LLM can produce a confident-sounding PRD, positioning tagline, SQL summary, or executive status memo that looks polished on the surface while hiding fatal defects:
- An A/B test plan on `200` users/day that takes `5 months` to power, paired with daily `p < 0.05` peeking and a broken `52/48` staging split.
- A UX flow spec that covers only happy paths and leaves an unconfirmed `Downgrade to Free` button that deletes access on a single click.
- An urgent recommendation to roll back a checkout UI because blended conversion fell `8.2% -> 7.1%`, missing **Simpson's Paradox** when both Desktop and Mobile actually rose `+1.0 pp`.
- A hero headline repeating an executive's buzzword request (*"revolutionary next-gen AI platform saving 10 hours a week"*) with zero proof.

Domain SOPs act as the **missing linter for judgment work**.

---

## 3. Why Progressive Disclosure + Role-Scoped Plugins Beat Giant `AGENTS.md` Files

Two empirical findings drive this repository's structure:

1. **Instruction-Following Decay (`IFScale`):** Model compliance degrades monotonically as standing directive counts rise—slowly on flagship models and sharply on faster/smaller models. Keeping the active instruction load small (`<= ~30` crisp directives per loaded `SKILL.md`) preserves high adherence across model tiers.
2. **The "Too-Obedient Anchoring Trap" (ETH Zurich `AGENTS.md` Study):** Verbose, always-on instruction files loaded into every turn inflate cost and *reduce* task success when models rigidly apply heavy workflows to simple questions.

To avoid both traps:
- **Zero always-on `rules/AGENTS.md`:** None of the 7 plugins inject standing rules into unrelated conversations.
- **Role-scoped packs:** Users enable only the plugins matching their function (e.g., `engineering-sops` + `product-sops`), keeping discovery overhead minimal.
- **Two-tier `SKILL.md` + `references/`:** Core workflow and gates sit in `SKILL.md` (`57–64` lines); deep rubrics, formulas, and templates stay on disk in `references/` until the active task requires them.
- **Explicit negative triggers:** Every `description` names adjacent skills it must *not* handle (`Do not use for...`), keeping `30/30` trigger-routing clean even with all 27 skills enabled simultaneously.
