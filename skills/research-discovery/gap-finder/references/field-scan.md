# Field scan

Find gaps in a field (a topic or a set of papers) that are worth solving. The
gap need not be large. Do not train the user to find it; find it for them, with
evidence they can check.

## 1. Scope

Do not block on intake. Ask one question only if the topic is too broad to name
its main papers; otherwise state the assumed scope and proceed.

## 2. Collect

Use the papers the user supplied. Otherwise search for primary sources: a recent
survey as a map, then the key papers, following citations back to where a result
was first shown. Run several queries with different terms. Read the theorem,
assumptions and experiment setup, not only the abstract. Without search access,
work from what was supplied and say that nothing else was checked.

## 3. Compare

One row per paper: setting, assumptions, what is proved or shown, evidence.
Every filled cell has a source; an unread cell says `unread`.

Candidates come from: an assumption the applications break; upper and lower
bounds that do not match; a method that does more than its theorem covers; a
setting no result covers; papers that contradict each other; an unexplained
result. Tag each `author-stated` or `inferred`, with its source.

An empty cell is not a candidate. It may only mean a paper was missed: search
for that exact case first.

## 4. Closure check

First write the gap as an exact statement (object, assumptions, conclusion).
Then look for it under other names and in later citing papers, and compare it
with the other paper's theorem, not its abstract. Also check the source paper's
own appendix. Status:

- `closed by X` — drop it.
- `partly closed by X; what remains: ...` — only the remainder is a candidate,
  restated exactly.
- `not found closed` — list the searches or papers checked. Never write "open":
  a search cannot prove it.
- `unchecked` — could not check. It cannot pass.

## 5. Test, when behaviour in practice decides it

Only after the closure check, and only when the gap depends on how a method
actually behaves. Reasoning settles many theory gaps without any experiment.

1. State the prediction and what result would kill the gap.
2. A small test (CPU, a few minutes, synthetic data, installed packages only,
   in a temporary directory) runs without asking. Anything more — real data,
   GPU, long training, downloads, installs, unfamiliar code — needs the user's
   agreement first.
3. Reproduce the known behaviour where the theory holds before testing where it
   should not. Otherwise a bug looks like a gap.
4. With no way to run code, give the test plan and mark it `not tested`. Never
   report a number, run or output you did not get.

Hand a larger study to `experiment-design` and a reimplementation to
`paper-to-code`, if available.

## 6. Worth solving

A candidate passes only if all hold:

1. **Not found closed** (section 4).
2. **Someone cares** — one sourced line naming the result, method or system held
   back.
3. **Not trivial** — try the obvious extension briefly; if it works, drop it.
4. **Within reach** — a first step and a tool to try. The user has the final say,
   since it depends on their skills and time.

Then check the question: both a yes and a no answer should teach something.

These are screens, not a motivation case. Building that case is the next step
for the one gap the user picks (`gap-motivation-builder`, if available). Do not
propose the solution method, and do not rank by your own sense of novelty.

## 7. Report

Short list of passing gaps, strongest evidence first. For each:

- **Question:** one exact, answerable question
- **Source:** author-stated or inferred, with citation
- **Closure:** status from section 4, with what was checked
- **Evidence:** `shown by reasoning` / `suspected` / `observed in a toy test
  (setting, seeds)` / `not tested`
- **Who cares / why not trivial / first step:** one line each

Then **Dropped:** each rejected candidate with its reason in one line. Zero
passing gaps is a valid result; do not promote a weak one to fill the list.
