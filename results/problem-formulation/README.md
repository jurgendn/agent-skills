# problem-formulation: skill vs no skill (2026-12-24)

`claude -p --safe-mode --tools "" --model sonnet`, skill body appended to the system prompt, graded blind to the
arm by the same model. Cases: `skills/research-discovery/problem-formulation/evals/evals.json`, written before
the skill. The skill was not revised after any run.

Bar, fixed before the first run, held-out cases only: at least 3 more of 30 justification passes than no skill,
and no fewer passes than no skill on either control.

**Result: bar NOT met.** The justification gain is large; one control got worse.

| held-out case (5 runs) | with skill | no skill |
|---|---|---|
| vague "why do street trees die" | 20/20 | 14/20 |
| transformer named first (floods) | 20/20 | 10/20 |
| simple method is enough (control) | 10/10 | 10/10 |
| method justified by a shown failure (control) | **8/10** | 10/10 |
| total | 58/60 | 44/60 |
| justification assertions | 30/30 | 15/30 |
| mean output tokens | 1622 | 1502 |

Development cases (3 runs, shaped the skill, not evidence): 27/27 vs 16/27.

The two control failures, read against all ten answers for that case: both arms raise the same re-entry concern
and suggest checking it first, so the arms differ less than 8/10 vs 10/10 suggests. One failed answer did withhold
acceptance ("isn't yet justified as the fix", method made conditional on a check), despite the skill saying to call
a method justified when it follows from an observed failure. The other ("justified for ... but not yet for ...")
reads much like a passing one; the grader split them. Scores are left as graded. Why the skill hedges is a guess:
its "require a check" steps may push that way.

Caveats: the justification assertions ask for what the skill's steps tell the model to produce, and the same
author wrote both, so the gain partly measures instruction-following, not proven usefulness. Invented cases,
one model, one turn, same-model grading, description triggering not tested. One answer per case per arm was read, and the openings of all control-case answers.

Rerun: `python3 -I results/problem-formulation/run.py [dev|heldout]`.
