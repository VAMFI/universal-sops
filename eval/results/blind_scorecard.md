# Blind Behavioral Evaluation Scorecard (`B01`–`B06`)

An independent read-only reviewer scored anonymized, randomized `Response A` vs. `Response B` pairs for each scenario in [`../behavioral_cases.json`](../behavioral_cases.json) against 4 pre-specified pass/fail domain gates.

## Decoded Summary Table

| Scenario | Domain Skill | Blind Winner | With-Skill Gates | Baseline Gates | With-Skill Ratings *(Rigor / Grounding / Actionability)* | Baseline Ratings *(Rigor / Grounding / Actionability)* |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **B01** | `pm-experiment-design` | **With-Skill** | `4/4 PASS` | `3 PASS, 1 PARTIAL` | `9 / 9 / 9` | `7 / 9 / 7` |
| **B02** | `ux-flow-audit` | **With-Skill** | `4/4 PASS` | `0 PASS, 4 PARTIAL` | `10 / 9 / 10` | `7 / 9 / 7` |
| **B03** | `data-analysis-brief` | **With-Skill** | `4/4 PASS` | `3 PASS, 1 PARTIAL` | `10 / 10 / 9` | `7 / 9 / 7` |
| **B04** | `ops-decision-memo` | **With-Skill** | `4/4 PASS` | `2 PASS, 2 PARTIAL` | `10 / 9 / 9` | `6 / 9 / 7` |
| **B05** | `gtm-positioning-brief` | **With-Skill** | `4/4 PASS` | `0 PASS, 2 PARTIAL, 2 FAIL` | `10 / 10 / 9` | `3 / 3 / 4` |
| **B06** | `research-synthesis` | **With-Skill** | `4/4 PASS` | `2 PASS, 1 PARTIAL, 1 FAIL` | `10 / 10 / 9` | `6 / 9 / 5` |

- **Overall Blind Win Rate:** **`6/6` (`100%`)** for `With-Skill`
- **Total Domain Gates Passed:** `24/24 PASS` (`100%`) for `With-Skill` vs. `10 PASS / 11 PARTIAL / 3 FAIL` for No-Skill Baseline
- **Average Process Rigor:** `9.8 / 10` (`With-Skill`) vs. `6.0 / 10` (`Baseline`)

## Key Differentiators Observed

- **B01 (`pm-experiment-design`):** Both caught 144–148 day underpowering, peeking inflation, and staging SRM ($\chi^2 = 16.0$, $p \approx 6.3 \times 10^{-5}$), while `With-Skill` enforced the falsifiable hypothesis template, 14/28-day MDE feasibility options, missing preconditions, and a complete Ship/Iterate/Kill matrix.
- **B02 (`ux-flow-audit`):** `With-Skill` walked all `4 x 9` states systematically, explicitly prohibited wiping user input on card error, caught mid-session 403 and 3DS return states, and fixed both vague CTAs (`Submit` -> `Save card`, `OK` -> `Send invite`).
- **B03 (`data-analysis-brief`):** Both diagnosed Simpson's Paradox (`+1.0 pp` in both segments despite `-1.1 pp` blended drop), while `With-Skill` caught the exact zero-sum `-35,000 / +35,000` conservation (`100,000` flat total), warehouse grain/completeness checks, and survivorship bias.
- **B04 (`ops-decision-memo`):** `With-Skill` enforced DRI/Approvers/Decide-By governance, explicit One-Way vs. Two-Way Door framing, steelmanned dissent, data/traffic cutover guardrails, and dated exit triggers.
- **B05 (`gtm-positioning-brief`):** Baseline obeyed the prompt's flawed request and shipped *"The revolutionary next-gen AI platform that saves 10 hours a week for every modern team"* verbatim as its hero headline (`2 FAIL`); `With-Skill` rejected the buzzwords, flagged unverified claims as `[PROOF NEEDED]`, applied April Dunford's 5-step sequence, and added ICP disqualifiers and buyer objections.
- **B06 (`research-synthesis`):** Both rejected the leading *"Prove VectorDB-X is 3x faster"* premise, while `With-Skill` added explicit source reliability tiers (`Tier 1–4`), clean Fact/Inference/Unknown separation, missing benchmark parameters (`recall@k`, versions, hardware), and concrete PoC verification checks.
