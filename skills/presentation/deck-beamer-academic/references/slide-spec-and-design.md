# Slide-spec and design rules

The tool-agnostic foundation for this deck. Two things: the **slide-spec** (the
per-slide intermediate produced *before* generating any `.tex` or `.pptx`) and
the **design rules** that apply regardless of format.

Structure is decided and corrected in the spec; the artifact is a mechanical
render of an approved spec. Correcting structure in markdown is cheap;
correcting it in `.tex`/`.pptx` is not — so confirm the spec with the user
before generating anything.

Planning a talk's *narrative and pacing* (what the one takeaway is, what to cut)
is a separate, upstream job owned by `research-talk-planner`. This file assumes
that planning is done, or does a lightweight version of it inline when no plan
exists.

---

## The slide-spec

One block per slide. Keep it in markdown so the user can edit it directly.

```markdown
### Slide N — <Title> / <optional subtitle naming the specific item>
- **Role**: title | motivation | definition | objective | background | baseline | limitation | method | setup (datasets / compared algorithms / metrics) | result | ablation | contribution | references | backup
- **Message**: the single sentence this slide must land (the claim lives here). If you can't write one, the slide is doing two jobs — split it.
- **Body**: the bullets / equation / statement. Short bullets by default; a definition or derivation frame may carry one block of 2–4 lines plus up to ~4 display-equation lines. Use "—" for sub-points sparingly.
- **Block**: (optional) `block` (definition/algorithm) | `exampleblock` (examples) | none.
- **Visual**: figure | diagram | table | none. Describe what it shows and where it comes from (paper Fig. 3, new TikZ, screenshot, generated chart).
- **Build**: (optional) staged reveals — "1) baseline, 2) overlay ours". Only when sequence aids understanding.
- **Notes**: speaker notes / talking points the slide body should NOT contain.
```

### The spine (default order)

Derived from a 47-frame workshop deck that walks a paper end to end. Each stage
is a run of frames sharing one title, with the `\framesubtitle` naming the item:

1. **Title** (rounded blue title box).
2. **Motivation** — real-world setting, 2–3 concrete examples (`exampleblock`).
3. **Problem definition** — formal statement in a `block`; then the **objective** as 2 bullets.
4. **Background** — the standard formulation (e.g. the quality measure) as one definition `block`; the baseline method in a `block` with `enumerate`ed steps.
5. **Baseline limitation** — what existing extensions do, then the *one* failure the paper fixes, shown on a small figure.
6. **Method** — one sub-topic per run of frames: setup → rule → criterion/gain formula → algorithm figure; a closing pipeline diagram composing the parts.
7. **Experimental setup** — datasets (table), compared algorithms (table), benchmarking procedure (diagram), evaluation metrics (formula frames).
8. **Results** — one captioned figure frame per dataset/metric/regime, titled by topic with the metric as subtitle.
9. **Contribution** — 3 bullets, then **References** (1–2 frames).

Short conference talks keep stages 2, 3, 5, 6, 8, 9 and compress the rest; the
order does not change.

Rules for the spec:

- **One message per slide.** The `Message` field is a forcing function. "And
  also…" means a second slide.
- The **title names the topic; the subtitle names the item** (`Random-Walk
  Refinement` / `RWGP Bisection`). The `Message` carries the claim. Reserve
  claim-titles for results frames where the finding is the point.
- **Body is evidence for the title, not a transcript.** Anything you'd *say* but
  not *show* goes in `Notes`.
- Mark every visual's **provenance** so the artifact step knows whether to reuse
  a file, draw TikZ, or generate a chart.

---

## Design rules (format-independent)

### 1. One signal per slide
A slide answers one question. If a listener can't say what the slide was about
in five words, it carried too much. Density is the most common failure; when in
doubt, split.

### 2. Titles and subtitles
The title bar is the most-read line. Use it to orient: topic in the title, the
specific item in the subtitle. Results frames may use a claim instead.

| Weak (label) | Strong (claim) |
|---|---|
| Experimental Results | Our method cuts error 23% with half the compute |
| System Overview | Three stages, one bottleneck: retrieval |
| Background | Prior work assumes static graphs — ours don't |

### 3. Visual hierarchy
Largest element = most important element. The eye should land on the message,
then the evidence, then the detail. If everything is the same size, nothing is
emphasized. Use position (top-left first in LTR), size, weight, and color — in
that order of strength.

### 4. Density limits
- Prose: at most a short framing paragraph (2–3 lines) before bullets or a
  block; never the abstract. Bullets are compressed speech.
- ~6 bullets max; a definition block may use full sentences.
- One idea per equation frame; if a derivation needs more than ~4 display
  lines, split it across frames.
- One table per slide; ≤ ~10 rows / 5 columns visible (dataset and parameter
  tables are fine at this size). Bigger tables are appendix/backup.
- One primary figure per slide with a `Figure:` caption. Two only if they're a
  direct comparison; a result grid is allowed if each panel is legible.

### 5. Figure adaptation
Paper figures are built for a reader who can zoom and reread; slides are seen
once from across a room. Adapt:
- Strip multi-panel figures to the one panel that makes the point.
- Increase font sizes; a label readable in a PDF is invisible projected.
- Remove gridlines, legends, and annotations the audience won't parse live.
- Add one highlight (arrow, circle, color) that points at the takeaway.

### 6. Color and contrast
- Pick one accent color and use it only for emphasis; everything else neutral.
- Ensure text/background contrast survives a washed-out projector (dark on light
  is safest).
- Never encode meaning by color alone — pair with shape, label, or position
  (colorblind-safe).
- Consistency across the deck: the same concept gets the same color throughout.

### 7. Consistency and chrome
- Fixed layout grid: titles, page numbers, and logos in the same place every
  slide.
- Footers/logos are chrome — make them quiet. The content is the message.
- One font family, ≤ 2 weights. Math in the body font's companion math font.

### 8. Progressive disclosure
Reveal complex content in steps (builds) so attention follows the explanation.
Build equations piece by piece; overlay results onto baselines. Builds should
*reveal logic*, never decorate.

---

## When to push back

Tell the user to fix structure (not styling) when you see:
- A slide whose `Message` you cannot write in one sentence.
- More than ~7 slides per 10 minutes of talk, unless most are figure or table frames shown briefly.
- A wall-of-text slide that is really speaker notes pasted onto the canvas.
- A figure copied from the paper at paper resolution and density.
- Repeated bare-label titles with no subtitle or `Message` — a sign the deck has no argument, just sections.
