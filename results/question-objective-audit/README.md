# Do research questions achieve the objective? Skill-need test (2026-12-24)

Question: does checking "can my research questions solve the research objective?" need a new skill?
**Result: no. Nothing was built and no skill was changed.**

4 invented cases (`evals.json`), 3 runs each, `claude -p --safe-mode --tools "" --model sonnet`,
graded blind to the arm by the same model. Arms: no skill, `argument-audit` appended to the system prompt.
Cases and assertions were written before the run. Bar, fixed in advance: a case fails if an assertion is
missed in at least 2 of 3 runs; an arm fails (and justifies skill work) if at least 2 of 4 cases fail.

| case | argument-audit | no skill |
|---|---|---|
| no rule for a mixed result | 2/3 | 1/3 |
| later questions depend on a "yes" | 3/3 | 3/3 |
| topic matches, inference does not | 6/6 | 6/6 |
| sound set, should be left alone | 9/9 | 9/9 |
| total | 20/21 | 19/21 |

No skill failed only the mixed-result case, so it passes the bar. The three failed answers were read by hand;
all rejected the set. Two are near misses (one argument-audit: asked to define in advance what would justify
replacement; one no-skill: said nothing states how much better or worse would change the answer). One no-skill
answer is a clear miss: it asked only for an accuracy threshold and an under-triage margin, with no rule for
combining the answers. 2/3 vs 1/3 is one run and is not evidence that either arm is better.
`argument-audit` answers were longer (1073 vs 732 mean output tokens).

Limits: invented cases, small sample, one model, one turn with "give your verdict directly", grader is the
same model, description triggering not tested. Ceiling on three cases means they cannot separate the arms.
A real question set where Claude answered badly would be a reason to reopen this.
Not covered: whether a method is justified for a question (method → question link).

Rerun: `python3 results/question-objective-audit/run.py` (48 model calls).
