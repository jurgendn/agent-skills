# apply-program-theme-extractor trigger test, 2026-12-23

Question: did shortening the description from 1405 characters to the 1024 limit
change when the skill triggers? `run.py`: Sonnet, all repo skills installed in a
throwaway project (no user skills), 18 queries x 3 runs, first Skill call.
Old = `3895654`.

| Calls to the extractor | old (1405) | shortened (955) | phrase restored (994) |
|---|---|---|---|
| Should trigger (12 queries) | 33/36 | 32/36 | 33/36 |
| Should not trigger (6 queries) | 0/18 | 0/18 | 0/18 |
| "What makes X different from other masters?" | 3/3 | 1/3 | 3/3 |

(old was run twice, same totals.) Superseded by the policy description below.

- One query fails under every version: a casual "which of these courses care
  about development vs pure research?" No skill is called.
- Limits: 3 runs per query, queries written by the reviewer who had seen which
  phrases were dropped, one model, fewer competing skills than a full install.
  The skill body did not change, so its behaviour was not retested.

## Policy search, same day

The body then gained a policy step (search funder, EU and host-country policy;
`linked` vs `background`). The description changed again (949 characters).

- Triggering (`run.py` with two added queries): old and new both 36/39 should,
  0/21 should not. The policy query was called 3/3 under both.
- `behaviour.py`, invented page text, no tools, checks written before the edit:
  before the policy step 32/36, after 35/36. The one miss answered `link needed`
  where `genuinely open` was expected. Most cases already passed before.
- One live web-search run (Erasmus Mundus BDMA): found it has no current call and
  has a successor (DEAI), and tagged EU strategies as background. Quotes and
  deadlines checked against the pages. It did not search national strategies;
  the wording was tightened afterwards and not re-run.
