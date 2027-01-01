# research-proposal-writer eval, 2027-01-01

Lean run: `claude-sonnet-5-6`, effort low, 1 run each, no tools, SKILL.md only
(no references file), graded by hand by the skill's editor. Skill at PR #89;
"old" is `main`. Cost about $0.18.

| Eval | Version | Result |
|---|---|---|
| 1 PhD, Germany | new | Pass: intake first, asks for template and early evidence, outline promised before prose |
| 2 next paper | new | Partial: claim, baselines, fallbacks, ask; decision points not dated in weeks |
| 3 refine draft | new | Not testable: the prompt says a draft is attached but none is; only the two quoted lines were diagnosed |
| 4 EDA + pilot | new | Pass; the 40%/6% EDA is not explicitly labelled exploratory |
| 4 EDA + pilot | old | Pass, about equal to new |

Eval 4 does not separate the versions: the old skill already disclosed the
pilot, reserved the untouched data and kept to a proposal. No evidence here that
the early-evidence section changes behaviour.

## Rerun of evals 3 and 4 with rewritten prompts

Eval 3 now includes a draft; eval 4 now asks for all nine results of a finished
analysis, including a gain on features picked from the test year. All data is
invented. Same setup, 1 run each.

| Eval | Version | Result |
|---|---|---|
| 3 refine draft | new | Pass: ranked diagnosis first (no question, promised outcome, task list, no evaluation or fallbacks), then a skeleton |
| 4 nine results | new | Mostly pass: refuses to include all nine, says the 2026 gain cannot lead, discloses 2025, drops five with reasons; no timeline |
| 4 nine results | old | Mostly pass: same two catches, moves the extra results to an appendix, has a timeline |

Eval 4 still does not separate the versions. On this model, the new
early-evidence section shows no measured benefit.
