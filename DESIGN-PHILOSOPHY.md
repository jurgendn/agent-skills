# Design Philosophy

This repository is shaped by a few practical ideas rather than by one grand
theory. The goal is to make agent help more auditable: each skill should have a
clear trigger, a clear non-goal, and an output the user can inspect.

## Core Principles

**Narrow roles beat universal assistants.** Research work mixes teaching,
brainstorming, verification, review, writing, and implementation. Those are
different jobs, so the skills separate them instead of asking one assistant persona
to do everything at once.

**Cognitive and metacognitive layers are separate.** The skills split into two
families. The cognitive family (`professor-mentor-technical-teaching`,
`theory-proof-sketcher`, `theory-paper-to-theorem-distiller`) builds domain
competence; its relevant literature includes worked examples and heuristics. The
metacognitive family (`knowledge-debt-audit`, `naive-student`, the comprehension
gates) audits whether the user's monitoring of their own understanding is
calibrated, using metacognition in Flavell's sense [1]. The distinction has a
design consequence: audit probes interrupting a teaching flow can erode the
worked-example benefit, since self-explanation prompts carry a real opportunity
cost for novices [2]. A gate should therefore fire one sharp probe on the
load-bearing step, then teaching resumes.

**Understanding must be demonstrated.** The repo treats fluent explanation as weak
evidence for two documented reasons. Self-rated understanding is systematically
inflated until the person is forced to generate a step-by-step causal explanation,
at which point ratings collapse: the illusion of explanatory depth [3]. Processing
fluency can also masquerade as knowledge: re-reading and recognition feel like
understanding, but retrieval without the source present is a stronger discriminator
[4]. Self-report cannot gate anything by itself, because people missing a skill may
also lack the metacognition to notice [5]. Stronger checks therefore ask the user
to derive, predict, construct a counterexample, teach back, or solve a graded
exercise without looking at the answer. Where a probe elicits confidence alongside
the answer, confident-wrong is treated as more toxic than hesitant-wrong, following
certainty-based marking [6].

**Probes ask for inferences, not paraphrase.** Learners who benefit from worked
examples spontaneously generate self-explanations: inferences connecting steps that
the text left implicit. Weaker learners often say "makes sense" and move on [7].
This yields the repo's probe taxonomy: justification ("why does step N follow from
step N-1?"), anticipation ("without looking, what must the next step accomplish?"),
and violation ("if assumption A is dropped, which step fails first?"). The grading
rule follows directly: paraphrase is not understanding. A passing answer must add
an inference not present in the source.

Two calibrations matter. First, prompted self-explanation has evidence across
domains, including biology [8], probability, geometry tutoring, and programming,
with positive meta-analytic support [9], but targeted prompts beat generic ones.
No skill should issue a vague instruction like "explain your understanding of X."
Second, the effect is most relevant where material has causal or logical dependency
structure: proofs, derivations, mechanisms, and code. It is weaker for arbitrary
facts, so probes should fire only on dependency-structured content. One caveat:
most of this evidence concerns learners acquiring new material. Using the same
probes to audit whether an expert internalized AI-assisted work is an extrapolation.
The mechanism plausibly transfers, but no cited study tests that exact case.

**Wrong answers should diagnose which wrong model.** In exercise generation,
multiple-choice distractors should come from known misconceptions rather than
random perturbations, following the Force Concept Inventory design [10]. A wrong
choice then identifies which wrong mental model the learner holds, not merely that
one exists. A second archetype pairs this with an attractive intuitive-but-wrong
answer that only yields to deliberate verification, after the Cognitive Reflection
Test [11]. This directly probes whether the user accepts the fluent answer without
checking.

**Learning needs retrieval and spacing.** Practice testing and distributed practice
have broad support across materials and settings [12]. Retrieval combined with
spacing is a practical learning core [13]. In this repo, that becomes a simple
rule: important errors, proofs, and concepts should return later under changed
cues, not only be reviewed immediately. The 1-week -> 1-month -> 3-month rhythm
used by some skills is an operational heuristic, not a universal optimal interval.

**A study book is built to be practised, not reread.** `study-book` gives every
idea a story, statement, small checked example and connection, with a seven-stage
story flow whose turn is the limit that forces the next idea. Each Part has one
style. Depth (familiar material) is laid out map-first; Foundation (new or weak
material) is laid out cases-first, with the map as a closing summary, because a
map read before the comparison answers it. Style also sets how readily figures are
drawn and how deep sections go, so one book can serve a reader who is new to some
Parts and solid in others without a second switch. The layout and the two styles
are a *house style*, not an evidence claim: no study is cited for either order or
the seven stages, and expertise reversal (Kalyuga et al. 2003, abstract only
read) motivates the split without testing it. The book tells its reader this too: its opening states
the principles, labels the design choices as such, and lists outcomes the reader
can check alone, promising no exam or admission result. The one evidence-backed commitment it rests on
is the retrieval point above [12]: each Part is designed to be covered and
retold, and is "done" when the reader can rebuild it without help, not when it
has been read. Where the reader can already predict, choose or
reject something, the book asks them to commit before it answers, and a figure
they must judge does not carry the verdict in its caption; this is also a house
style. Earlier summaries still state their conditions in full, even when a later
question can then be answered by applying them, on the judgement that a blurred
summary costs the reader more than an easier question. A summary or answer claims
no more than the
worked material it restates, in every Part. Exercises are deliberately not part
of the book; they are handed
to `concept-exercise-generator`, so the book never doubles as its own test.

**A central idea is carried by two compared cases, not one.** The study book
teaches each Part's central idea with two worked cases, a prompt for the reader
to compare them *before* an alignment table (for new material on an earlier page;
for familiar material it is only a check on a principle already stated), then the
principle and the spine diagram, and closes the Part with a transfer question that gives no hint. The
evidence is *supported* for the combination, not for an order: with one story,
a stated principle, summary, or diagram barely raised unhinted transfer, while
two stories raised it from 21% to 45%, and a principle added to two stories
raised it again from 40% to 62% [44]; comparing the same two cases beat reading
them separately, 48% vs 19%, and only 16% of separate readers linked the cases
on their own [45]. That is why the reader, not the author, does the comparing:
a ready-made table was not what those studies tested. "Close pair first for a
new reader" rests only on the abstract-level claim that maximizing variability
is not always the best route to transfer [46], and is a default, not a finding.
Limits: students (including high-school students) and negotiation novices, puzzle and
negotiation tasks rather than mathematics, one principle each, mostly immediate
tests, and best transfer rates near 50–60%. The book's placement of these
pieces inside a Part, including cases ahead of the principle for new material,
remains house style. A connection between Parts follows the same logic: it names
correspondences and what does not carry over, because an analogy that matches
only surface features does not transfer. Recurring patterns are pointed out only
after the new principle and collected at the end of the book, so they do not give
a comparison away; this too is house style. So is the loop the book shows its
reader (compare, name what is shared, say when it holds, try it somewhere new,
revise on failure): the cited studies do not establish each step. A missed
transfer question therefore asks which correspondence or condition was
overlooked. They stay a table in the book rather
than a separate registry file with a validator, until real books show names
drifting.

**Variation matters.** Reusing the same prompt can test recognition rather than
ownership [4]. Variable-cue re-probes ask for transfer, boundary cases,
perturbations, or the load-bearing reason so the user has to regenerate the
dependency in a fresh form.

**Productive failure is useful when bounded.** For theorem-heavy learning,
attempting a proof or counterexample before reading the canonical solution can
improve conceptual understanding and transfer in scoped mathematics settings [14].
The repo uses this as a bounded protocol: try first, record the failure point, then
compare with the source.

**Interleaving is selective.** Interleaving helps most when the learner must
discriminate between similar tools or cases [12]. The skills should not randomize
everything; they should interleave concepts that are genuinely confusable.

**AI output creates knowledge debt.** If the user builds on an AI-produced result
they cannot regenerate, the work may be finished but the reasoning is borrowed.
`knowledge-debt-audit`, `naive-student`, and spaced re-probes exist to surface that
borrowed dependency before it becomes load-bearing. The audit's reactive mode is
the illusion-of-explanatory-depth procedure made operational [3]: elicit a
self-rating, force generative explanation of the load-bearing step, then re-rate.
The gap between ratings is the debt signal.

**Teaching an honest novice repays debt, but only if the novice pushes back.**
Explaining a result to a naive student is grounded in the protégé effect:
learners expend more effort, and learn more, when the goal is to teach an agent
than to learn for themselves, an effect most pronounced for lower-achieving
learners [25]. But the benefit is not automatic. Tutors default to a
*knowledge-telling bias* — summarizing the source with little elaboration — and
reflective knowledge-building is elicited specifically when the tutee asks
questions that require an inferential answer [26]. Merely explaining to a passive
fictitious student can even underperform plain self-explanation [27]. This shapes
`naive-student`'s design: the novice must be confused in a way that forces
elaboration, and its confusion must be *earned from the actual explanation*
rather than scripted. A canned "I don't get it" is knowledge-telling bait; an
inference-demanding question is what turns teaching into learning. The skill is
therefore the repayment counterpart to `knowledge-debt-audit`'s detection.

**A collaborator helps by co-constructing, not by solving.** `whiteboard-peer`
co-solves the unfinished middle rather than handing over an answer, following the
ICAP ordering: Interactive (co-generative) engagement tends to beat Constructive,
which beats Active, which beats Passive [28]. But the collaborative advantage is
fragile and conditional. In peer-tutoring data, "constructive" tutor dialog was
associated with *lower* learning when it reinforced wrong solutions or gave away
answers, while facilitative dialog helped [29]; and meta-analytically,
collaborative problem solving's effect on cognitive skills is real but only
upper-middle, moderated by group size and scaffolding [30]. Hence the skill's hard
constraint: commit real partial attempts and genuine disagreement, but *never take
over the full solution*. A peer that solves it for you converts an Interactive
exchange into passive receipt and can actively depress learning. This is the same
productive-failure discipline [14] enacted in dialogue: the struggle has to stay
the user's.

**When the roles run simultaneously, they interfere — so the interference is what
the design must legislate.** The discussion mode inside `flow-learn-new-topic` and
`flow-deep-understanding` puts the novice, the peer, and the professor in one live
session, which is not simply the three skills added together. Two collisions have to
be resolved explicitly or the session degrades into the lecture it was chosen to
avoid. First, if the peer answers the student's question, the elaboration the
protégé effect depends on [25], [26] is performed by the peer rather than the user,
and it is precisely the answer-giving tutor dialog associated with *lower* learning
[29]. Hence: the user always responds first, and the peer's default move is to
challenge an answer already given, not to supply one. Second, the novice's playback
is only diagnostic if its model was built from the user's words alone — so the
student may use nothing but what was spoken aloud in the session, and tags each
accepted link by source. That tagging carries the real result: a model that holds on
peer- or mentor-supplied links is borrowed, not owned, which is `knowledge-debt-audit`'s
subject rather than evidence of understanding. The professor correspondingly splits
three ways, because moderating is not teaching and neither is grading, and
`professor-critic` in particular cannot fire mid-session — it demands a finished
artifact, a named reader, and an acceptance bar that live thinking-stage work does
not have. This mode is a *gate verifier* rather than a fourth orchestrator: users
reach for discussion while already inside a learning flow, so it belongs to those
flows' gates, not to a separate skill they would never think to invoke.

**Note-taking advice needs the same epistemic flags as writing advice, because the
strongest-sounding findings are the weakest ones.** The `note-method.md` protocol in
`init-workspace` distills the controlled note-taking literature, and doing so
honestly required demoting three claims that the popular synthesis of that
literature states confidently. First, structured formats (Cornell, Parallel)
outscoring unstructured linear notes is real [34], but it is an *overall achievement*
difference, not a retention mechanism — the same trial found the time×group
interaction non-significant, meaning no method decayed more slowly. Writing "Cornell
aids retention" would invert what the data show. Second, the widely repeated
cognitive-load story — digital feels easiest, therefore it is processed shallowly —
is contradicted by that study's own regressions, where cognitive load had no
significant association with retention while motivation was the strongest predictor
across every method. The design consequence is the opposite of the folklore: a rule
that makes the vault tedious is a cost against retention, not a neutral tradeoff, so
the protocol is forbidden from adding friction on cognitive-load grounds. Third, the
efficiency results for LLM note expansion (~47% less text written, ~44% less time)
come from a twelve-person study [35] that never measured retention at all, so the
protocol flags expansion *efficiency-only* and keeps the user's review-and-edit step
mandatory rather than assuming the encoding benefit survives automation.

That mandatory review is not merely a hedge against unmeasured risk; it is the part
with the best support. Meta-analytically, the medium of capture matters far less
than what happens afterwards [36], and handwriting's small achievement advantage is
*conditional on the notes being reviewed over time* — it disappears without review,
even though typing reliably produces greater volume [37]. More notes are not better
notes, and a capture nobody returns to earns nothing regardless of how it was
recorded. This is why the protocol treats the expand pass as the load-bearing step
rather than the capture pass, and why an unreviewed model expansion is classified as
a transcript rather than a note.

The same discipline resolves the one place where LLM note tooling quietly
contradicts the learning literature. "Query your notes instead of re-reading them"
is defended by appeal to retrieval practice, but retrieval practice is supported
when *the human* retrieves; asking a model to search and synthesize delegates the
retrieval and the benefit with it. This is the identical failure that
`knowledge-debt-audit` exists to detect and that `whiteboard-peer` guards against by
refusing to complete the solution [29] — so the protocol permits querying to
*locate* what to re-derive, then requires closing the answer and reconstructing it.
Preserving the raw capture beside the expansion is the note-taking form of the same
provenance rule the learn-flows' discussion mode enforces with `[USER]`/`[PEER]`
tags: a note that reads as yours but was largely generated is a debt, and the
system has to keep the distinction visible rather than let clean prose erase it.

**Methodology advice needs the same flags — and sometimes the arithmetic has to be
checked, not just the provenance.** `research-codebase`'s evidence base extends the
note-taking discipline above to experimental-practice guidance, and doing so honestly
required three separate kinds of demotion. First, a *misattribution* repaired: the
frequently quoted "85% of results reproduced with author assistance vs 4% without" is
Raff's independent study cited by the NeurIPS reproducibility report [42], measured
against a 63.5%-of-255-manuscripts baseline and flagged by those authors themselves as
likely selection-biased — secondary summaries routinely restate it as the conference
program's own finding. Second, a paper *cited and partly declined*: Wolter et al. [41]
argue for packaging, CI, and type checking in ML research, which this repo's
minimum-viable stance defers; the skill adopts its seeds/pinning/one-command items and
declines the rest using the paper's own "only when appropriate" hedge, because its
measurements concern released artifacts rather than in-flight work. Silently citing a
source that argues against one's own position is the weaker move; naming the decline is
the honest one. Third — and the reason this principle is worth recording separately —
a proposed metric *failed on its own arithmetic*. Michelucci and Venturini's Composite
Overfitting Score [40] is not identifiable: under the published formula, overfitting
drives both terms below their optimum and yields the same side of 1 that the paper's
interpretation text labels underfitting, and both of its worked examples are same-side
cases so the defect is never exercised. Its companion LOR statistic has a sign
convention fixed by an error-type metric that silently inverts for accuracy-type ones —
a trap live inside the paper, whose planning table uses F1 while its results table uses
MAE. The durable rule: verifying that a source exists and says what it is quoted as
saying is not sufficient for a source that proposes a *computation*. Recompute its
worked examples and test the untested branch before importing it. Here the resolution
was to keep the paper's table format and emit the four raw quantities instead of any
composite, since separate columns are strictly more informative and have no convention
to get wrong.

**Writing advice is mostly untested craft.** The writing skills, especially
the writing stage-group in `flow-paper-lifecycle`, distill canonical expert
advice such as Halmos [15] and Krantz
[16], but treat that advice as expert testimony rather than settled evidence. Where
writing folklore has been tested, the results are mixed: large-scale abstract
analysis found that shorter abstracts predicted fewer citations, while shorter
sentences helped specifically in mathematics and physics [17]; readability appears
to be declining over time [18]; and title-length effects are contested [19], [20].
Every writing rule should therefore carry an epistemic flag such as expert,
supported, contested, or refuted. The same anti-hallucinated-consensus discipline
used by the literature skills applies to the writing-advice literature itself.

**Writing that follows a train of thought hides its dependencies.** A draft written
in the order ideas occurred often carries connective reasoning that stayed in the
author's head, plus claims that outrun their support: dropped hypotheses, quantifier
inflation, or correlation stated as cause. Draft audits should make this checkable:
classify claims by support status, validate paragraph flow as an argument, and
report broken inferences separately from cosmetic gaps by quoting the exact
sentence.

**Auditing an argument means checking the link, not the conclusion.** The
`argument-audit` skill reconstructs an argument into claim, stated support, and
unstated warrant, then interrogates the inference itself — a true conclusion can
rest on a broken argument. This is the critical-questions method from
argumentation theory: each argumentation scheme carries a fixed set of questions
that attack a premise, attack the conclusion on external grounds, or attack the
premise-to-conclusion step [21], [22], and reconstructing the structure before
attacking it is the argument-mining move [21]. The skill stays Socratic and
human-in-the-loop for an evidence-backed reason: LLMs are unreliable at this
exact task. They detect fallacy structure at near-chance accuracy [23], and
self-critique tends to degrade a model's own reasoning while a *sound external*
check improves it [24]. So the skill does not hand over a machine verdict; it
walks the user to construct the counterexample themselves. That move is also the
illusion-of-explanatory-depth procedure [3] applied to one's own argument: force
generative explanation of the load-bearing step and the gap becomes visible. The
handoff to `theorem-and-claim-audit` for a written report is the same
generation/audit split applied at the level of interaction mode — dialogue when
the user should earn the weak link, report when they want it handed over.

**Generation and audit are separate jobs.** Following the narrow-roles principle,
drafting (`flow-paper-lifecycle` stage 10), results prose (`results-writeup`), citation checking
(`citation-auditor`), and submission readiness (`submission-readiness-audit`) are
separate skills with explicit boundaries. A drafting skill should prepare handoff
to the relevant audit or review skill rather than silently grading its own output.

**Process rigor must not multiply artifacts.** Separating generation from audit
is about *passes*, not *files*. The workspace research pipeline
(`init-workspace`'s `_shared/agents/pipeline.md`) began as four agent files
whose stages each wrote their own output (`research.md`, `draft.md`,
`review.md`, `cited.md`); in practice this produced swarms of tiny intermediate
files the user could not track and re-read costs at every stage. It was
consolidated into one four-pass protocol (evidence → draft → review → verify)
run inside the artifact's own file — scaffolding sections (evidence table,
inline review items) live in the working file and are compressed away by the
final pass — with a size gate so small notes skip the pipeline entirely. The
durable rule: a quality process may add passes over an artifact, but its net
file output should be the artifact itself; and rigor should scale with the
stakes of the artifact, not apply uniformly to every note.

**"Add structure only when the pain justifies it" assumes a user who can refactor.**
The repo's default is minimum-viable practice, deliberately deferring heavyweight
tooling until a project is large enough to pay for it [38]. `research-codebase`
*rejects* that stance, and the exception is principled rather than a lapse: its users
are strong mathematically and cannot code, so they will neither recognize the pain nor
be able to execute the refactor it is supposed to trigger. Deferral in that setting
does not postpone structure; it produces `train_v2_final_REAL.py` and results that
overwrote each other. The generalization is that defer-until-it-hurts is advice for
someone who will feel the hurt and can act on it — where that does not hold, the small
fixed skeleton is given once, up front, and growing it is forbidden. Note which
minimalism survives the inversion: the skill still refuses packaging, CI, and abstract
config systems. What changed is *when* the contract is fixed, not how much machinery
there is.

The corollary matters more than the principle. **A requirement that depends on the user
remembering something is not a requirement.** The same skill previously satisfied its
own command-to-result rule with a hand-maintained mapping file, which is exactly the
artifact that rots first and is impossible to maintain at all once a sweep has hundreds
of runs. Provenance is therefore written by the machine on every run, missing metrics
fail loudly at run time rather than surfacing as a hole in a table 200 runs later, and
the paper's table is generated rather than transcribed. This is the sibling of the
artifact rule above: that one says a quality process should not multiply *files*, this
one says it should not multiply *obligations*. Where a rule can be discharged by a
mechanism, stating it as a discipline is a design failure.

That principle also fixes what counts as verification when the user cannot read the
code. Plausible-looking code that executes and is wrong is the characteristic failure
mode of agent-written research tooling, and the COSEAL guidelines name it explicitly
[43]; a non-programmer cannot catch it by inspection. So the harness is verified by
running it end-to-end, and its checks are chosen to be ones the user can confirm are
*mathematically* the right checks even without being able to write them — determinism
under a repeated seed, disjoint train/test indices, agreement with a known reference
solution. Writing the checks this way is what makes the division of labor honest: the
agent owns the code, the user still owns the criterion.

One evidence-backed protocol falls out of the same skill and is worth recording because
it contradicts a convenient default. **No fixed number of seeds is defensible.**
Henderson et al. [39] ran ten trials differing only in random seed, split them into two
groups of five, and the two groups formed statistically different distributions; they
decline to recommend a trial count and point to bootstrap confidence bounds instead.
Hardcoding "five seeds" — the intuitive default, and the exact configuration shown to
come apart — is therefore not licensed. The operational consequences are mechanical:
aggregate every run matching a configuration and never the maximum or the best few,
report a bootstrap interval rather than only a standard deviation, and treat a wide
interval as a demand for more seeds rather than an invitation to a bolder claim.

**A gap is not reported open until someone has looked for its solution.** The
`gap-finder` field scan records `closed by` / `partly closed by` / `not found
closed` / `unchecked`, never "open", and compares exact statements, since a
result under stronger assumptions closes only part of a gap. The motivating
observation is one case study: of 13 Erdős problems listed as open that an AI
agent addressed, 8 turned out to be already solved in the literature
(arXiv 2601.22401, abstract). Separately, LLM-generated ideas lost their novelty
advantage once experts executed them (arXiv 2506.20803, abstract, NLP only), so
the skill does not rank by model-judged novelty. The "worth solving" screens are
a design choice, not a tested result.

**A gap is an absence; a motivation is a consequence.** Finding a hole in the
literature and justifying work on it are different jobs, so `gap-finder` and
`gap-motivation-builder` are separate skills. The design follows the
gap-spotting vs. problematization distinction from research-methodology work:
most research questions are constructed by spotting an absence ("understudied",
"no prior work"), but absence alone is compatible with "not worth doing", and
gap-spotting tends to reproduce rather than challenge the assumptions of the
literature it extends [31]. The motivation skill therefore refuses absence as
motivation and probes a consequence chain instead — what fails today, for whom,
why the obvious extension doesn't close it, why now, and what filling it
unlocks — a structure that deliberately tracks the Heilmeier catechism's core
questions ("How is it done today, and what are the limits of current
practice?", "Who cares? If you succeed, what difference will it make?") [32].
The load-bearing probe is "why hasn't this been done?", whose three answers
route differently: trivial (not a paper), done under another name (route to
literature search), or a genuine blocker — and the blocker is what makes a
later method non-arbitrary, because the method must be an answer to it. The
skill's output is desiderata derived *before* any design exists, so that a
proposed solution is answerable to the motivation rather than retrofitted onto
it; proposing the method itself is out of scope by construction.

**A proposal promises questions, not outcomes.** A research proposal is a
forward-looking artifact whose main results do not exist yet, so it is judged on
plausibility and feasibility. EDA or a pilot may support that judgment, as
exploratory material showing the work is worth doing, but is never the
contribution or a test on the data that suggested the hypothesis. This forces a register distinct from paper
prose. `research-proposal-writer` therefore requires objectives phrased as
falsifiable questions or checkable deliverables where either answer is
informative, and flags guaranteed results ("will outperform") as a proposal
failure mode. Its methodology rule — an argument for why the planned operations
are the best attack, never a bare task list, since "most proposals fail because
they leave reviewers wondering what the applicant will actually do" — and its
three-reviewer-questions opening (what will we learn, why is it worth knowing,
how will we know the conclusions are valid) come from Przeworski and Salomon's
committee-craft essay [33]. Its section skeleton and checkable-milestone rule
("mid-term and final exams") track the Heilmeier catechism [32] — the same
question set `gap-motivation-builder` uses, applied at a different stage: the
motivation skill uses it to derive desiderata *before* any design exists, while
the proposal skill uses it as the document skeleton once a direction is chosen.
Like the writing-advice literature, proposal-writing guidance is expert
testimony and committee craft rather than experimental evidence, and carries
the same epistemic discipline.

**Code design starts from the representation, and the source is practitioner
testimony.** `code-design-judgment` is distilled from Linus Torvalds's public
writing. The sources it rests on are the 2006 git-list email ("Good
programmers worry about data structures and their relationships"), the 2015
Linux Foundation interview, and the regression rule in the kernel's "Getting
the code right" chapter. The kernel coding-style and management-style
documents are also sources, but they are collectively maintained, so they are
not attributed to him personally. The 2016 TED linked-list example could not
be verified because its transcript was not retrievable, so the skill presents
that example as its own. The performance rule draws on his October 2026
page-refcount thread, which carries its own warning that its synthetic
benchmark exaggerates the gain. The step order and the output rules are this
repo's interpretation, and the sources are expert testimony, not experimental
evidence. A small forced-on eval (2026-11-27, same model answering and grading,
tools disabled) did not support the starting claim that a default agent patches
instead of redesigning: without the skill, the model already made the main
representation move on most prompts. The skill's gains were small and
concentrated in a few behaviors, and cost longer answers. The current wording
combines two earlier versions. A smaller run on four selected evals found it
ahead of no skill on Sonnet and not clearly ahead on Haiku, which is too little
data to generalize. Remove any step that changes nothing.

**Split skills when the process diverges; mode-switch when only parameters
differ.** Several skills serve two audiences or artifact variants from one
skill body: `deck-beamer-proposal-report` covers proposal defenses and progress
reports, `peer-review-writer` carries meta-review and emergency-review modes,
`ielts-grammar-coach` carries a general-English mode, and
`research-proposal-writer` covers both the multi-year PhD proposal and the
next-paper advisor pitch. The rule behind these choices: when two variants
share the same skeleton and failure modes and differ only in calibration
parameters (reader, time horizon, one conditional section), splitting them
produces near-identical `description` fields that degrade triggering — agents
match on descriptions, and two skills competing for the same phrasings pick
wrongly. A single skill with an explicit mode question resolves the ambiguity
at intake instead. Conversely, when the variants demand different *processes*
(the author/reviewer split between `reviewer-response-strategist` and
`peer-review-writer`, or the qualitative/scored split between
`apply-package-auditor` and `apply-dossier-evaluator`), they stay separate
skills with mutually disambiguating descriptions.

### Declared versus inferred selection criteria

`apply-program-theme-extractor` was split out of the theme screen because
characterising what a target selects for is answerable with no applicant
evidence in play, and is normally run over a whole candidate list before any
one target is compared to a profile — a different process from the fit verdict,
which needs the applicant. The split carries one durable rule that any skill
touching selection criteria must preserve: **a declared criterion and an
inferred one do not have the same authority.** A declared theme is published
selection content and can disqualify a target; an inferred theme is the agent's
hypothesis about the selector and may only reweight the emphasis and order of
real evidence. Inference is exactly where a fit screen degenerates into the
framing generator it exists to prevent — some theme can always be inferred — so
the guard is four-part: a cross-tier evidence bar (two sources from two
different tiers of the evidence hierarchy, at least one of them funding- or
curriculum-level, with URLs and access dates), a recency window so a stale
portfolio is not reported as a current scope, an **exclusion test** — a scope
that rules nothing out is a description of the field rather than a theme — and
a mandatory status label in the output rather than advisory prose, with
`genuinely open` and `link needed` preserved as legitimate visible outputs. An
inferred theme never drops a target. The exclusion test is the load-bearing
guard: an inference procedure without a falsification step will always find
something, which is the mechanism by which a fit screen turns into the framing
generator it was built to prevent.

The same skill fixes the boundary of what may count as institutional evidence
at all. An individual person's research is not an institution's selection
scope — generalising from a few faculty pages manufactures a criterion nobody
published — so person-level inference stays with
`apply-research-direction-mapper` and only aggregate, published roster
composition counts at the programme level. A country is likewise not evidence
on its own. The skill actively searches funder, supranational and host-country
policy, but a policy counts only when a programme or funder page adopts it
(policy objective → adopting page → what is selected); otherwise it is reported
as background, never as a theme or a national tendency. This is a design choice,
not a tested result. And because live-lookup methods scale their cost with the
candidate list, the search itself is budgeted — a cheap pass over every target
answering only "declared or not", then the expensive inference pass restricted
to targets still alive after the user's other filters, with an explicit
stopping rule once the gates pass.

The same skill carries a second, on-request product — a programme profile of
selling points, intended graduate, and expected learning outcomes — and it is
kept in the same skill only because it reads the same pages for the same unit.
Its rule extends the declared/inferred distinction: **what a programme offers is
not what it selects for.** Selling points are the institution persuading
applicants, so they carry an `advertised` label, must survive a swap test (a
claim every competitor makes is not a differentiator) and a backing check, and
never count as theme evidence or drop a target. Formal learning outcomes and
graduate profiles are `declared`; destination data is `evidenced`; the three
labels are reported separately because a brochure and its data can disagree,
and the disagreement is itself the finding. Downstream, goal fit against the
intended graduate may flag and reweight but never drop — only a declared theme
can — and a statement that repeats the brochure back to its authors is evidence
of nothing.

### Audience provenance: whose convention is this?

`apply-cv-reviewer` records a failure mode that is general beyond CVs. Nine
university career-office pages on academic CVs were distilled to ground the
skill; eight are written for the faculty and postdoc **job market** or state no
audience, and one addresses applicants **to** a graduate programme. They give
opposite advice on the most visible property of the document: the job-market
sources converge on cumulative multi-page comprehensiveness (2–7 pages,
"completeness is more important than brevity"), while the applicant-facing
source specifies one to two pages and notes that most courses do not want a CV
at all.

The risk is not that the guidance is wrong. It is that the majority guidance is
correct for a different reader, is far better represented in what a model has
absorbed, and produces a confident, fluent, wrong review finding — telling a
prospective PhD student their CV is too short. Volume of agreement was
measuring corpus composition, not consensus.

So a distilled reference is not finished when its claims are attributed and
graded by strength. Each claim also carries **who it was written for**, and the
skill states the resulting rule in the negative, where it actually binds:
*never report a short application CV as a weakness on length alone, and never
recommend exhaustiveness.* This is the same discipline the family already
applies to national conventions — describe what the receiving institution
expects, route the specific to the live call — extended to the guidance
literature itself. Where a source's own audience is not stated, that is
recorded as unknown rather than assumed, and where a page could not be fetched,
the provenance caveat travels with the quote.

## References

[1] J. H. Flavell, "Metacognition and cognitive monitoring: A new area of
cognitive-developmental inquiry," *American Psychologist*, vol. 34, no. 10,
pp. 906-911, 1979. doi:
[10.1037/0003-066X.34.10.906](https://doi.org/10.1037/0003-066X.34.10.906).

[2] A. Renkl, "Learning from worked-out examples: A study on individual
differences," *Cognitive Science*, vol. 21, no. 1, pp. 1-29, 1997. doi:
[10.1207/s15516709cog2101_1](https://doi.org/10.1207/s15516709cog2101_1).

[3] L. Rozenblit and F. Keil, "The misunderstood limits of folk science: an
illusion of explanatory depth," *Cognitive Science*, vol. 26, no. 5, pp. 521-562,
2002. doi:
[10.1207/s15516709cog2605_1](https://doi.org/10.1207/s15516709cog2605_1).

[4] A. Koriat and R. A. Bjork, "Illusions of competence in monitoring one's
knowledge during study," *Journal of Experimental Psychology: Learning, Memory,
and Cognition*, vol. 31, no. 2, pp. 187-194, 2005. doi:
[10.1037/0278-7393.31.2.187](https://doi.org/10.1037/0278-7393.31.2.187).

[5] J. Kruger and D. Dunning, "Unskilled and unaware of it: How difficulties in
recognizing one's own incompetence lead to inflated self-assessments," *Journal
of Personality and Social Psychology*, vol. 77, no. 6, pp. 1121-1134, 1999. doi:
[10.1037/0022-3514.77.6.1121](https://doi.org/10.1037/0022-3514.77.6.1121).

[6] A. R. Gardner-Medwin, "Confidence assessment in the teaching of basic science,"
*Association for Learning Technology Journal*, vol. 3, no. 1, pp. 80-85, 1995.
doi: [10.1080/0968776950030113](https://doi.org/10.1080/0968776950030113).

[7] M. T. H. Chi, M. Bassok, M. W. Lewis, P. Reimann, and R. Glaser,
"Self-explanations: How students study and use examples in learning to solve
problems," *Cognitive Science*, vol. 13, no. 2, pp. 145-182, 1989. doi:
[10.1207/s15516709cog1302_1](https://doi.org/10.1207/s15516709cog1302_1).
Note: this is a small-N study; the transferable content here is the probe-design
principle, not the effect size.

[8] M. T. H. Chi, N. de Leeuw, M.-H. Chiu, and C. LaVancher, "Eliciting
self-explanations improves understanding," *Cognitive Science*, vol. 18, no. 3,
pp. 439-477, 1994. doi:
[10.1207/s15516709cog1803_3](https://doi.org/10.1207/s15516709cog1803_3).

[9] K. Bisra, Q. Liu, J. C. Nesbit, F. Salimi, and P. H. Winne, "Inducing
self-explanation: A meta-analysis," *Educational Psychology Review*, vol. 30,
pp. 703-725, 2018. doi:
[10.1007/s10648-018-9434-x](https://doi.org/10.1007/s10648-018-9434-x).

[10] D. Hestenes, M. Wells, and G. Swackhamer, "Force Concept Inventory," *The
Physics Teacher*, vol. 30, no. 3, pp. 141-158, 1992. doi:
[10.1119/1.2343497](https://doi.org/10.1119/1.2343497).

[11] S. Frederick, "Cognitive reflection and decision making," *Journal of Economic
Perspectives*, vol. 19, no. 4, pp. 25-42, 2005. doi:
[10.1257/089533005775196732](https://doi.org/10.1257/089533005775196732).

[12] J. Dunlosky, K. A. Rawson, E. J. Marsh, M. J. Nathan, and D. T. Willingham,
"Improving Students' Learning With Effective Learning Techniques: Promising
Directions From Cognitive and Educational Psychology," *Psychological Science in
the Public Interest*, vol. 14, no. 1, pp. 4-58, 2013. doi:
[10.1177/1529100612453266](https://doi.org/10.1177/1529100612453266).

[13] S. K. Carpenter, S. C. Pan, and A. C. Butler, "The Science of Effective
Learning With Spacing and Retrieval Practice," *Nature Reviews Psychology*,
vol. 1, pp. 496-511, 2022. doi:
[10.1038/s44159-022-00089-1](https://doi.org/10.1038/s44159-022-00089-1).

[14] M. Kapur, "Productive Failure in Learning Math," *Cognitive Science*, vol. 38,
no. 5, pp. 1008-1022, 2014. doi:
[10.1111/cogs.12107](https://doi.org/10.1111/cogs.12107).

[15] P. R. Halmos, "How to Write Mathematics," *L'Enseignement Mathematique*,
vol. 16, pp. 123-152, 1970. doi:
[10.5169/seals-43857](https://doi.org/10.5169/seals-43857).

[16] S. G. Krantz, "How to Write Your First Paper," *Notices of the AMS*,
vol. 54, no. 11, pp. 1507-1511, 2007.

[17] C. J. Weinberger, J. A. Evans, and S. Allesina, "Ten Simple (Empirical) Rules
for Writing Science," *PLOS Computational Biology*, vol. 11, no. 4, e1004205,
2015. doi:
[10.1371/journal.pcbi.1004205](https://doi.org/10.1371/journal.pcbi.1004205).

[18] P. Plaven-Sigray, G. J. Matheson, B. C. Schiffler, and W. H. Thompson, "The
readability of scientific texts is decreasing over time," *eLife*, vol. 6,
e27725, 2017. doi:
[10.7554/eLife.27725](https://doi.org/10.7554/eLife.27725).

[19] A. Letchford, H. S. Moat, and T. Preis, "The advantage of short paper titles,"
*Royal Society Open Science*, vol. 2, no. 8, 150266, 2015. doi:
[10.1098/rsos.150266](https://doi.org/10.1098/rsos.150266).

[20] F. Didegah and M. Thelwall, "Which factors help authors produce the highest
impact research? Collaboration, journal and document properties," *Journal of
Informetrics*, vol. 7, no. 4, pp. 861-873, 2013. doi:
[10.1016/j.joi.2013.08.006](https://doi.org/10.1016/j.joi.2013.08.006).

[21] J. Lawrence and C. Reed, "Argument Mining: A Survey," *Computational
Linguistics*, vol. 45, no. 4, pp. 765-818, 2020. doi:
[10.1162/coli_a_00364](https://doi.org/10.1162/coli_a_00364).

[22] D. Walton, C. Reed, and F. Macagno, *Argumentation Schemes*. Cambridge:
Cambridge University Press, 2008. doi:
[10.1017/CBO9780511802034](https://doi.org/10.1017/CBO9780511802034).

[23] I. Robbani, T. Hirst, et al., "Flee the Flaw: Annotating the Underlying
Logic of Fallacious Arguments Through Templates and Slot-filling," 2024. Preprint.
Note: reports state-of-the-art language models detecting fallacy templates at
~0.47 accuracy; cited for the limitation, not a settled effect size.

[24] K. Stechly, K. Valmeekam, and S. Kambhampati, "On the Self-Verification
Limitations of Large Language Models on Reasoning and Planning Tasks,"
arXiv:2402.08115, 2024. doi:
[10.48550/arXiv.2402.08115](https://doi.org/10.48550/arXiv.2402.08115).

[25] C. C. Chase, D. B. Chin, M. A. Oppezzo, and D. L. Schwartz, "Teachable
Agents and the Protégé Effect: Increasing the Effort Towards Learning," *Journal
of Science Education and Technology*, vol. 18, no. 4, pp. 334-352, 2009. doi:
[10.1007/s10956-009-9180-4](https://doi.org/10.1007/s10956-009-9180-4).

[26] R. D. Roscoe and M. T. H. Chi, "Tutor learning: the role of explaining and
responding to questions," *Instructional Science*, vol. 36, no. 4, pp. 321-350,
2008. doi:
[10.1007/s11251-007-9034-5](https://doi.org/10.1007/s11251-007-9034-5).

[27] Z. Pi et al., "Is self-explanation better than explaining to a fictitious
student when learning from video lectures?" *British Journal of Educational
Technology*, vol. 53, no. 6, 2022. Note: cited as a boundary condition (passive
fictitious-audience explanation underperformed self-explanation); exact DOI not
verified here.

[28] M. T. H. Chi and R. Wylie, "The ICAP Framework: Linking Cognitive Engagement
to Active Learning Outcomes," *Educational Psychologist*, vol. 49, no. 4,
pp. 219-243, 2014. doi:
[10.1080/00461520.2014.965823](https://doi.org/10.1080/00461520.2014.965823).

[29] C. Borchers et al., "Combining Dialog Acts and Skill Modeling: What Chat
Interactions Enhance Learning Rates During AI-Supported Peer Tutoring?" 2024.
Preprint. Note: reports that give-away or incorrect-reinforcing "constructive"
tutor dialog correlated with lower tutee learning; cited for the limitation, not a
settled effect size.

[30] E. Xu, W. Wang, and Q. Wang, "The effectiveness of collaborative problem
solving in promoting students' critical thinking: A meta-analysis based on
empirical literature," *Humanities and Social Sciences Communications*, vol. 10,
art. 16, 2023. doi:
[10.1057/s41599-023-01508-1](https://doi.org/10.1057/s41599-023-01508-1).

[31] J. Sandberg and M. Alvesson, "Ways of constructing research questions:
gap-spotting or problematization?" *Organization*, vol. 18, no. 1, pp. 23-44,
2011. doi:
[10.1177/1350508410372151](https://doi.org/10.1177/1350508410372151). See also
M. Alvesson and J. Sandberg, "Generating research questions through
problematization," *Academy of Management Review*, vol. 36, no. 2, pp. 247-271,
2011. doi: [10.5465/amr.2009.0188](https://doi.org/10.5465/amr.2009.0188).

[32] G. H. Heilmeier, "The Heilmeier Catechism," DARPA.
[https://www.darpa.mil/about/heilmeier-catechism](https://www.darpa.mil/about/heilmeier-catechism).
Attributed to Heilmeier's tenure as DARPA director (1975-1977); cited as the
canonical question set for motivating proposed research, not as an empirical
study.

[33] A. Przeworski and F. Salomon, "The Art of Writing Proposals," Social
Science Research Council, 1988/1995.
[https://www.ssrc.org/publications/the-art-of-writing-proposals/](https://www.ssrc.org/publications/the-art-of-writing-proposals/).
Cited as expert committee-craft testimony on proposal writing, not as an
empirical study.

[34] M. Yıldırım, "The effects of note-taking methods on lasting learning: the
role of motivation and cognitive load," *Frontiers in Psychology*, vol. 16, art.
1697151, 2026. doi:
[10.3389/fpsyg.2025.1697151](https://doi.org/10.3389/fpsyg.2025.1697151).
Randomized trial, n = 134, four methods, four-week retention test. Cited for
three results: only Cornell-vs-linear survived correction; the time×group
interaction was non-significant, F(3,129) = 1.82, p = 0.146; and motivation
predicted retention (β = 0.50-0.60, p ≤ 0.003) while cognitive load did not.

[35] F. Huq, A. Samee, D. C. Lin, X. A. Tang, and J. P. Bigham, "NoTeeline:
Supporting Real-Time, Personalized Notetaking with LLM-Enhanced Micronotes," in
*Proc. 30th Int. Conf. on Intelligent User Interfaces (IUI '25)*, 2025. arXiv:
[2409.16493](https://arxiv.org/abs/2409.16493). Cited for efficiency only —
47.0% less text written, 43.9% less time, 93.2% factual correctness (HHEM), n =
12. The authors state explicitly that they did not measure long-term retention.

[36] D. Voyer, S. T. Ronis, and N. Byers, "The effect of notetaking method on
academic performance: A systematic review and meta-analysis," *Contemporary
Educational Psychology*, vol. 68, art. 102025, 2022. doi:
[10.1016/j.cedpsych.2021.102025](https://doi.org/10.1016/j.cedpsych.2021.102025).

[37] A. E. Flanigan, J. Wheeler, T. Colliot, J. Lu, and K. A. Kiewra, "Typed
Versus Handwritten Lecture Notes and College Student Achievement: A
Meta-Analysis," *Educational Psychology Review*, vol. 36, art. 78, 2024. doi:
[10.1007/s10648-024-09914-w](https://doi.org/10.1007/s10648-024-09914-w).
24 studies. Handwriting's achievement advantage is small (Hedges' g = 0.248) and
conditional on reviewing the notes; typing yields greater volume (g = 0.919).
Cited for the review-dependence, which is why the note protocol makes the user's
review pass mandatory.

[38] G. Wilson, J. Bryan, K. Cranston, J. Kitzes, L. Nederbragt, and T. K. Teal,
"Good enough practices in scientific computing," *PLOS Computational Biology*,
vol. 13, no. 6, e1005510, 2017. doi:
[10.1371/journal.pcbi.1005510](https://doi.org/10.1371/journal.pcbi.1005510).
arXiv:[1609.00037](https://arxiv.org/abs/1609.00037). Cited as the canonical
minimum-viable-practice stance this repo defaults to, including its own
"what we left out" deferral list — and as the stance `research-codebase`
deliberately inverts for users who cannot perform the refactor it presumes.

[39] P. Henderson, R. Islam, P. Bachman, J. Pineau, D. Precup, and D. Meger,
"Deep Reinforcement Learning that Matters," in *Proc. AAAI Conference on
Artificial Intelligence*, vol. 32, 2018. arXiv:
[1709.06560](https://arxiv.org/abs/1709.06560). Cited for the seed result: ten
trials differing only in random seed, split into two groups of five, produced
statistically different distributions (2-sample t-test across training,
t = -9.09, p = 0.0016). The authors explicitly decline to recommend a trial
count and point to bootstrap confidence bounds and power analysis instead.

[40] U. Michelucci and F. Venturini, "Best Practices for Machine Learning
Experimentation in Scientific Applications," arXiv:
[2511.21354](https://arxiv.org/abs/2511.21354), 2025. Preprint, 9 pages. Cited
for its planning/results table format only. Its LOR and COS statistics are
**not adopted**: COS is not identifiable (overfitting and underfitting fall on
the same side of 1 under the published formula, contradicting the paper's own
interpretation text, and both worked examples are same-side cases), and LOR's
sign convention inverts between error-type and accuracy-type metrics.

[41] M. Wolter, L. Veeramacheneni, and C. T. Hoyt, "More Rigorous Software
Engineering Would Improve Reproducibility in Machine Learning Research," arXiv:
[2502.00902](https://arxiv.org/abs/2502.00902), 2025. Crawl of repositories
linked from NeurIPS/ICML/ICLR/AISTATS/TMLR/MLOSS papers, 2018-2025. Cited both
for its adopted items (recorded seeds, pinned dependencies, one command that
re-runs every experiment) and as the instance of a source **partly declined**
with reason: its packaging/CI/type-checking recommendations target released
artifacts, and the paper itself qualifies them as applying "only when
appropriate."

[42] J. Pineau, P. Vincent-Lamarre, K. Sinha, V. Larivière, A. Beygelzimer,
F. d'Alché-Buc, E. Fox, and H. Larochelle, "Improving Reproducibility in Machine
Learning Research (A Report from the NeurIPS 2019 Reproducibility Program),"
*Journal of Machine Learning Research*, vol. 22, no. 164, pp. 1-20, 2021. arXiv:
[2003.12206](https://arxiv.org/abs/2003.12206). Cited for the code-submission
trend (<50% at NeurIPS 2018 to 74.4% at camera-ready in 2019 under an
expects-but-does-not-require policy) and as the attribution correction: the
85%-vs-4% reproduction figure is E. Raff, "A step toward quantifying
independently reproducible machine learning research," *NeurIPS*, 2019, cited
by this report against a 63.5%-of-255-manuscripts baseline and flagged there
for likely selection bias — not a finding of the NeurIPS program itself.

[43] T. Eimer, L. Schäpermeier, A. Biedenkapp, A. Tornede, L. Kotthoff, et al.
(COSEAL Research Network), "Best Practices For Empirical Meta-Algorithmic
Research," arXiv:[2512.16491](https://arxiv.org/abs/2512.16491), 2025. Cited for
the prototype-experiment stage (exercise logging, plotting, and resource
tracking end-to-end on dummy data before scaling, and extrapolate cost from it)
and for its warning that AI coding tools can produce clean-looking, executable,
yet wrong code whose output must be checked before it is relied on.

[44] M. L. Gick and K. J. Holyoak, "Schema induction and analogical transfer,"
*Cognitive Psychology*, vol. 15, no. 1, pp. 1–38, 1983, doi:
[10.1016/0010-0285(83)90002-6](https://doi.org/10.1016/0010-0285(83)90002-6).
Cited for the one-analog vs two-analog transfer rates, the failure of a stated
principle or diagram with a single analog, and schema quality predicting
transfer (full text read).

[45] D. Gentner, J. Loewenstein, and L. Thompson, "Learning and transfer: A
general role for analogical encoding," *Journal of Educational Psychology*,
vol. 95, no. 2, pp. 393–408, 2003, doi:
[10.1037/0022-0663.95.2.393](https://doi.org/10.1037/0022-0663.95.2.393). Cited
for comparison vs separate study of the same two cases and for learners rarely
comparing successive cases unprompted (full text read).

[46] D. Gentner and C. Hoyos, "Analogy and abstraction," *Topics in Cognitive
Science*, vol. 9, no. 3, pp. 672–693, 2017, doi:
[10.1111/tops.12278](https://doi.org/10.1111/tops.12278). Abstract only read;
cited only for its claim that maximizing variability is not always the best
route to generalization and transfer.
