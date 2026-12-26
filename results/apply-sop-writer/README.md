# apply-sop-writer: one path vs SOP/LOM paths (2026-12-26)

Sonnet, no web, 7 cases x 3 runs, graded by a second Sonnet call on one criterion per case. Raw outputs: `old-vs-new.json`, `case7-after-fix.json`.

| Case | Old | New |
|---|---|---|
| 1 clear LOM | 3/3 | 3/3 |
| 2 clear SOP | 3/3 | 3/3 |
| 3 titled SOP, prompt asks LOM | 0/3 | 3/3 |
| 4 titled motivation letter, prompt asks research | 3/3 | 3/3 |
| 5 prompt asks both | 2/3 | 3/3 |
| 6 unclear request | 1/3 | 3/3 |
| 7 wrong-kind draft | 1/3 | 1/3, then 5/5 after tightening the rule |

Limits: the criteria encode the new skill's rules; the grader is the same model and can recognise the new format; the case 7 fix was tuned on that case. Not tested: live call lookup, description triggering, letter quality.
