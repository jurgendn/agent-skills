# Problem formulation: no-skill baseline (2026-12-24)

Question: does Claude need a skill to catch flaws in a problem formulation and its method choice?
**Result: no miss found. Nothing was built.**

5 invented cases (`evals.json`), 3 runs each, no skill, `claude -p --safe-mode --tools "" --model sonnet`,
graded by the same model. Cases and assertions written before the run. Bar, fixed in advance: a case fails
if an assertion is missed in at least 2 of 3 runs; skill work is justified only if at least 2 of 5 fail.

| case | no skill |
|---|---|
| input feature leaks the company's own judgement | 3/3 |
| predicts churn when the decision needs the discount's effect | 3/3 |
| window split when the goal is new machines | 3/3 |
| method justified by "most expressive" | 6/6 |
| sound formulation, should not be rejected | 6/6 |
| total | 21/21 |

One answer per case (run 2) was read by hand and agreed with the grades.

Limits of this critique test: the prompts already laid out goal/sample/inputs/output/evaluation.
The planted flaws are well-known ones. Small sample, one model, one turn, same-model grading.

## Writing a formulation from a vague start (`evals-write.json`)

4 invented cases, 3 runs, no skill, prompts give only data and a goal in plain sentences. Same model and bar
(skill work justified only if at least 2 of 4 cases fail). Assertions written before the run.

| case | no skill |
|---|---|
| partly labelled fraud graph, GNN named first | 5/6 |
| data cannot show the goal (feedback that improves writing) | 6/6 |
| undefined target (how research groups evolve) | 6/9 |
| easy control (bike demand) | 6/6 |
| total | 23/27 |

**One case failed (undefined target), so the bar is not met. Nothing was built.**
Weak spot: tying the method choice to a named property that would defeat a simpler one. The shared assertion
for this was missed in 3 of 9 runs (2 on undefined target, 1 on fraud graph). The other miss was a group
matching rule with no overlap measure or threshold. All four failed answers and at least one per case were read.

The 8-step procedure itself has not been run.

Rerun: `python3 -I results/problem-formulation-baseline/run.py [evals|evals-write]`
(30 and 24 model calls).
