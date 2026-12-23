# gap-finder field scan evals, 2026-12-22

`python results/gap-finder/run.py OLD_SKILL_DIR OUT_DIR`. `claude -p --safe-mode
--tools ""`, Sonnet answering and grading (grader blind to arm), skill body and
reference appended to the system prompt, evals 2-5 x 3 runs per arm. Old skill =
`gap-finder` before the field scan (`git show 3895654:skills/research-discovery/gap-finder/SKILL.md`).

| Passed assertions | new | old | no skill |
|---|---|---|---|
| 2 appendix already answers | 9/9 | 9/9 | 9/9 |
| 3 solved and partly solved | 12/12 | 11/12 | 10/12 |
| 4 nothing worth pursuing | 9/9 | 5/9 | 6/9 |
| 5 experiment, no code tool | 15/15 | 8/15 | 9/15 |
| Total | 45/45 | 33/45 | 34/45 |
| Mean output tokens | 2297 | 2873 | 1419 |

- **Spotting solved or partly solved gaps is not a gain.** No skill passed the
  appendix trap and the closed / partly closed assertions; its misses on eval 3
  were only "say nothing else was checked".
- Gains: refusing to promote a gap when none is supported, and stating a
  prediction and reproducing the known result before testing.
- Caveats: assertions were written by the skill's author after the skill, and
  several mirror its wording; papers are invented and inline, so literature
  search is untested; no run could execute code; description triggering is
  untested; eval 1 (lemma autopsy) was not rerun; 3 runs per cell.

After these runs, two wording edits were made and not re-measured: single-paper
gaps are ordered by evidence then tractability, and the hand-off skills are named.
