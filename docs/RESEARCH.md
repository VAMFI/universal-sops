# Primary-Source Research & Domain Distillation

Every skill in `universal-sops` distills verified, primary-source craft from two bodies of knowledge: **(1) empirical agent-harness engineering**, and **(2) established disciplinary standards** for each job function.

---

## 1. Agent Skill Engineering & Instruction Science

| Source / Standard | Core Findings Distilled into `universal-sops` |
| :--- | :--- |
| **Agent Skills Specification (`agentskills.io`)** | Standardized portable `SKILL.md` directory contract (`name`, `description`, `license`, `metadata`, `references/`, `scripts/`, `assets/`), 3-stage progressive disclosure (Discovery -> Activation -> Execution), and kebab-case `name` matching parent directory. |
| **Anthropic Agent Skills & Evaluation-Driven Development (EDD)** | Treat `description` as the routing product; keep `SKILL.md` lean and modular; evaluate skills on **Selection Accuracy** (positive + negative triggers) and **Behavioral Execution** against baselines rather than eyeballing prose. |
| **`obra/superpowers` Pattern** | **Negative Triggers** (*"Do not use when..."*) prevent adjacent-skill hijacking; **Freedom Calibration** matches rigid checklists to fragile operations while leaving high-level synthesis open to context. |
| **`IFScale` & ETH Zurich `AGENTS.md` Research** | Keep loaded directives inside the `<= 35` sweet spot; avoid verbose always-on instruction bloat; use calm contract framing, positive instructions, and primacy/bookend placement (`Preconditions` at top, `Verification Gate` & `Failure Modes` at bottom). |

---

## 2. Functional Domain Sources by Plugin

### Engineering (`engineering-sops`)
- **Spec & Design (`sdlc-spec-design`):** Grounding in existing repo architecture before proposing abstractions; explicit contracts, trust boundaries, concurrency/idempotency, expand-and-contract migrations, and rollback safety.
- **Implementation (`sdlc-implement`):** Toolchain/convention discovery from repo manifests, thin vertical slices, real behavioral assertions, post-edit formatting/lint/typecheck/test verification.
- **Debugging (`sdlc-debug`):** Deterministic reproduction before editing, falsifiable hypothesis loops, sibling blast-radius auditing, clean instrumentation removal, and regression-test locking (fail-before / pass-after).
- **Refactoring (`sdlc-refactor`):** Michael Feathers (*Working Effectively with Legacy Code*) characterization tests to lock behavior before restructuring; Martin Fowler small green steps; strict separation of structural vs. behavioral diffs.
- **Review & Ship (`sdlc-review`, `sdlc-verify-ship`):** Reading full context beyond diff hunks, 5-tier priority audit (correctness -> contracts -> security -> tests -> maintainability), `Blocker`/`Important`/`Nit` severity, fresh-context independent verification, and honest disclosure of `Verification Gaps`.

### Product Management (`product-sops`)
- **Marty Cagan (*Inspired*, *Empowered*):** Four Big Risks audit (**Value, Usability, Feasibility, Viability**) and outcome-over-output framing—rejecting feature-factory wish lists.
- **Teresa Torres (*Continuous Discovery Habits*):** Opportunity Solution Trees (OST), divergent ideation, assumption mapping (Importance x Evidence), and **Riskiest Assumption Tests (RATs)** before committing build capacity.
- **Amazon Working Backwards / PRDs:** Explicit **Non-Goals**, edge states, and pairing primary metrics with **Guardrail Metrics**.
- **Ron Kohavi (*Trustworthy Online Controlled Experiments*):** Overall Evaluation Criterion (OEC), pre-launch sample-size/power sanity check ($n \approx 16 p(1-p)/\Delta^2$), **Sample Ratio Mismatch (SRM)** validity halt ($\chi^2$ check), anti-peeking / optional-stopping discipline, multiple-comparisons control, novelty/primacy cycles, workspace cluster randomization, and **Twyman's Law**.

### Design & UX (`design-sops`)
- **Nielsen Norman Group (Jakob Nielsen):** **10 Usability Heuristics** and the **0–4 Severity Scale** (`1` Cosmetic to `4` Usability Catastrophe), cleanly separating objective usability defects from subjective aesthetic taste.
- **W3C WCAG 2.2 AA & Ergonomics:** Contrast (`>=4.5:1` text, `>=3:1` UI/large), non-color status redundancy, keyboard operability & non-obscured focus (`2.4.11`), target sizing (`44px` mobile / `24px` dense desktop), `320px` reflow (`1.4.10`), and permanent form labels.
- **State Completeness & Microcopy:** Full 9-state journey matrix (first-run empty, zero-search, loading/duplicate-submit guard, partial/overflow, offline/timeout, inline validation without wiping inputs, permissions/entitlements, interrupted/3DS draft resume, destructive confirmation/undo) and 3-part error copy (*what happened -> why -> how to fix*).
- **Qualitative Bias Controls:** Bottom-up affinity clustering (`"[User] tries to [goal], hits [friction] because [cause]"`), `n/N` verbatim attribution, mandatory disconfirming evidence, and explicit audit for Confirmation, Recency, Leading-Question, False Consensus, and Availability biases.

### Data & Analytics (`data-sops`)
- **Semantic Layer / dbt Metric Contracts:** Single-source KPI contracts specifying mathematical formulas, numerator/denominator exclusions, zero-division handling (`NULLIF`), entity grain, canonical UTC timestamp, non-additive rollup warnings, lineage, SLA, and **Goodhart's Law** anti-gaming counter-metrics.
- **SQL QA & Statistical Traps:** Pre/post-join row-count checks for 1-to-many fan-out, `GROUP BY` primary-key uniqueness, trailing incomplete-period cutoffs, **Simpson's Paradox** (always report within-segment rates + mix shares alongside blended aggregates), **Survivorship Bias**, denominator drift, and Correlation != Causation discipline.
- **Ordered Anomaly Triage:** Strict 6-layer diagnostic order (BI/raw warehouse check -> dimension blast radius -> instrumentation -> ETL/schema drift -> external/mix shift -> product release) plus independent stream corroboration (e.g., DB/payment records vs. client events).

### Operations & Leadership (`ops-sops`)
- **Amazon Narrative Memos & Door Governance:** Ranked guiding tenets, **Two-Way Door vs. One-Way Door** reversibility tagging, mandatory `>= 3` options including Status Quo/incremental path, steelmanned FAQ/dissenting risks, single DRI, and Anti-Rewrite Guardrail (proving why incremental fixes fail a measured bottleneck).
- **Gary Klein (*Performing a Project Premortem*, HBR):** Prospective hindsight (*"Assume this failed 6 months from now—why?"*) paired with critical-path owners, dependency buffers, and leading early-warning tripwires.
- **Google SRE (*Postmortem Culture*):** Blameless systemic root-cause analysis (zero personal blame), verified UTC timeline, `TTD`/`TTM` metrics, and concrete **Prevent / Detect / Mitigate** actions with verification criteria (banning *"be more careful"*).
- **BLUF & Anti-Watermelon Status Reporting:** Objective Red/Yellow/Green criteria where stalled Yellows auto-escalate to Red, outcomes compared to baseline commitments, and binary leadership asks.

### Go-To-Market & Thinking (`gtm-sops`, `thinking-sops`)
- **April Dunford (*Obviously Awesome*, *Sales Pitch*):** Strictly ordered 5-step positioning sequence (**Competitive Alternatives -> Unique Attributes -> Value -> Best-Fit ICP + Disqualifiers -> Market Category**), persona split (Champion vs. Economic Buyer), objection handling, and banning unverified superlatives (`[PROOF NEEDED]` gates).
- **Voice-of-Customer (VoC) & Release Comms:** Separating underlying customer workflow pain from literal feature requests, ICP/revenue weighting, separating UX/enablement gaps from build work, and prominent breaking-change migration notices.
- **Barbara Minto (*The Pyramid Principle*) & Epistemic Synthesis:** Top-down **BLUF** inversion, **MECE** pillar grouping, source-reliability hierarchy (independent empirical benchmarks > vendor marketing), strict separation of **Verified Facts / Reasoned Inferences / Open Unknowns**, and mandatory disconfirming-evidence checks on leading prompts.
