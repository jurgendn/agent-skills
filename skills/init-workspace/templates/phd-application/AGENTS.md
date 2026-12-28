# AGENTS.md — Graduate Application: <CYCLE / YEAR>

Orientation for any agent operating on this PhD or Master's application vault. This file is the map and the rules; the application craft lives in the installed `apply-*` skills this file routes to. The vault tracks one application cycle across many programmes.

## This cycle

- **Degree level:** <PhD | research Master's | taught Master's | mixed>
- **Separate funding applications:** <none | names>

If either is still a placeholder, ask the user before planning. Each target's own degree level is recorded in its fit note and wins over this line.

## Operating contract

Read this before doing any work in this vault. Where a rule here conflicts with your own default behavior, this file wins, so the vault behaves the same across agents instead of varying with each one's defaults.

- **This is application-writing work, not coding.** Produce profile notes, CV, statements (SOP or letter of motivation), fit notes, and emails. Do **not** write code.
- **Every claim is grounded — never fabricate.** Facts about your record (papers, grades, roles) come from `profile/`; facts about a professor or program (recent work, lab direction) must cite a real, checkable source. Do not invent a publication, a professor's interest, or a program detail — a fabricated fit claim is worse than a missing one.
- **Ground from the source, not from memory.** When a claim needs backing, open the note, file, or URL and read it — don't answer from recall because a fact "seems well known." If the source isn't in front of you, fetch it or mark the claim unverified.
- **Mark uncertainty honestly.** If a fit angle or a professor's current focus is inferred rather than confirmed, flag it as tentative in `fit-notes/` rather than asserting it in a statement or email.
- **Report what you actually did, not what you intended.** Before marking a step, section, or check done, point to the artifact or source that shows it. If a step was skipped or a result is unverified, say so plainly — never present intended, plausible, or in-progress work as completed.
- **Check inputs before running a skill; ask for what's missing.** Each skill draws from specific folders (see *Routing*). `profile/` is the root source and must be populated first. Before running a skill, confirm its input folder(s) actually contain the needed documents; if a required input is empty or missing, **stop and ask the user to add it (or say where it lives) — do not proceed on an empty folder or fabricate the input.** (e.g. an eligibility check with `apply-dossier-evaluator` needs only `profile/` and a named target, so run it early; scoring also uses whatever `cv/` and `sop/` drafts exist and marks the rest ungraded.)

## What this vault is

A workspace for assembling and tracking a graduate application package: a reusable profile, an academic CV, per-programme fit notes and statements, outreach emails, recommender coordination, and a deadline tracker. It optimises for *reusing one strong profile across many programmes* without losing track of per-programme deadlines and tailoring.

## Layout

```text
profile/          # raw inputs: CV/resume, transcripts, research statements,
                  # project writeups, publication list, GitHub summary
cv/               # academic CV drafts (the polished artifact)
sop/              # per-programme statements: SOP, letter of motivation, proposal
fit-notes/        # one note per programme: theme, fit, deadline, status, interview prep
emails/           # cold emails and follow-ups to professors
recommenders/     # recommender list, request emails, packets
references/       # application-components-checklist
_dashboard/       # schools-tracker (read from fit-note frontmatter)
```

## Filename conventions

```text
sop/          sop-{school}-{program}.md   # sop-mit-eecs-phd.md
              lom-{school}-{program}.md   # lom-tudelft-cs-msc.md (also for lom+sop)
              proposal-{school}-{program}.md
fit-notes/    fit-{school}-{program}.md   # fit-tudelft-cs-msc.md
emails/       email-{prof}-{school}.md    # email-jordan-mit.md
recommenders/ rec-{name}.md               # rec-smith.md
```

A statement marked `other` is named for what the call names it, e.g. `personal-{school}-{program}.md`. Use short stable slugs and reuse the same `{school}-{program}` pair across folders, so two programmes at one university never share a file. For a joint or consortium programme, the consortium is the `{school}`.

## Fit-note frontmatter

Every fit note starts with this block; `_dashboard/schools-tracker.md` is built from it and nothing else. Leave a value empty when unknown, never guess it.

```yaml
---
school: TU Delft
program: Computer Science
degree: taught-msc        # phd | research-msc | taught-msc
deadline:                 # YYYY-MM-DD
funding_deadline:         # YYYY-MM-DD, only for a separate funding application
theme: unchecked          # core | adjacent | stretch | outside | none-declared | link-needed | unchecked
statement:                # sop | lom | lom+sop | other, as apply-sop-writer decides
letters: 0/2              # received / required by the call
status: researching       # researching | drafting | ready | submitted | interview | offer | rejected | dropped
call_url:
checked:                  # YYYY-MM-DD the call was last read
---
```

`link-needed` means the official page was not found; `unchecked` means nobody has looked. Only a theme the programme declares can justify `outside` or dropping a target; an inferred one is at worst `stretch`.

## Routing

| Need | Skill to use |
|---|---|
| `profile/` | `apply-profile-reader`, run **first** to build the reusable profile |
| `cv/` | `apply-cv-reviewer` to diagnose an existing CV; `apply-cv-builder` to build or revise |
| Programme theme and profile, in `fit-notes/` | `apply-program-theme-extractor` |
| Fit, in `fit-notes/` | `apply-program-fit-mapper`; `apply-research-direction-mapper` where a supervisor or faculty member matters |
| `sop/` | `apply-sop-writer` (it decides SOP or letter of motivation from the official prompt); `research-proposal-writer` for a research proposal; then `professor-critic` (reader: this programme's admissions reader; bar: shortlist/discard) |
| `emails/` | `apply-cold-email-drafter`, only where pre-application contact is expected; then `professor-critic` (reader: "busy PI triaging a full inbox"; bar: reply/delete) |
| `recommenders/` | `apply-recommendation-letter-strategist` |
| Before submission (coherence) | `apply-package-auditor` |
| Scoring, scholarship fit, eligibility | `apply-dossier-evaluator` |
| Interview or supervisor call, under `## Interview` in the fit note | `apply-interview-prep` |
| Feeling stuck | `apply-motivation-keeper` |

Use `flow-phd-application` to orchestrate the whole sequence when unsure what comes next; its stages apply to Master's applications too, skipping those a programme does not use.

## Default actions

- **Starting the cycle:** run `apply-profile-reader` over `profile/`; everything else draws from it.
- **Adding a programme:** create `fit-notes/fit-{school}-{program}.md` with the frontmatter above; record the theme and programme profile there (`apply-program-theme-extractor`); check eligibility if there is any doubt; then map fit; then write the statement.
- **Before any submission:** run `apply-package-auditor` across that programme's materials; only then set `status: ready`.
- **Any status change:** update the fit note's frontmatter. A target you give up gets `status: dropped`, not deletion.

## Rules

- **One profile, many tailorings.** Don't rewrite your story per programme; reuse the profile and adjust fit and emphasis. Inconsistent claims across statements are a red flag.
- **Every fit claim is evidenced.** A research supervisor or faculty fit cites specific recent work; a taught programme's fit cites its curriculum, tracks or thesis options on the official page. A topic match alone is neither.
- **The official call defines the requirements.** Documents, letter count, length limits and deadlines come from the live call, not from the checklist or memory.
- **Deadlines are the master clock.** Prioritise by deadline, not by enthusiasm.
- **Recommenders need lead time.** Track ask/sent/received per recommender in `recommenders/`; chase early, not the week before.

## Obsidian formatting rules

A few silent failures: the file saves fine but renders broken in Obsidian. Follow these whenever you write a note here.

- **Use soft wrapping, not hard wrapping.** Keep each prose paragraph or list item on one physical line and let Obsidian wrap it visually. Do not insert manual line breaks merely to satisfy a column width. Start a new physical line only for a new paragraph or Markdown structure such as a heading, list item, block quote/callout, table row, or code fence.
- **Frontmatter must be valid YAML and start on line 1** — nothing before the opening `---`, not a title or even a blank line, and no `#` heading above it.
- **Quote wikilinks in frontmatter.** A bare `related: [[other-note]]` is invalid YAML and makes Obsidian render the whole block as raw text. Use a quoted list on one line: `related: ["[[other-note]]", "[[a-summary]]"]`.
- **Quote any frontmatter value that contains a colon** (and values starting with `[`, `{`, `#`, `@`, `` ` ``, `!`, `&`, `*`, `>`, `|`, or a quote). A colon-space inside an unquoted value — most often a paper title with a subtitle, `title: Stochastic Blockmodels: First Steps` — makes YAML read it as a nested key, so the whole block fails to parse and renders as raw text. Wrap the value in double quotes: `title: "Stochastic Blockmodels: First Steps"`. The same goes for `authors`, `aliases`, or any field whose value has a `:` in it.
- **Never put a raw `|` in a table cell.** The pipe is the column separator, so an aliased wikilink `[[a-note|label]]` splits the cell and corrupts the table (stray `label]]` leaks into a phantom column). In a table use an unaliased link `[[a-note]]` or escape the pipe as `\|`. Aliased links are fine in prose — just never inside a table.
- **Inline math in a table must not contain a bare `|` either, and `\|` does not fix it.** The table parser splits the cell on `|` first, so `$d \ll |V|$` fragments into phantom columns. And `\|` is the wrong repair: inside `$...$` it renders as the norm symbol `‖`, silently changing the meaning. Use the LaTeX command for the bar you mean — cardinality / absolute value `|V|` → `$\lvert V\rvert$`, norm `\|x\|` → `$\lVert x\rVert$`, conditional `P(u|v)` → `$P(u \mid v)$`.
- **A bare `$` in prose can open math mode.** A second `$` later on the same line — a price like `$30k … $45k`, "raise $5M" — makes everything between the two render as italicised math. Escape literal dollar signs: `\$30k`.
- **`#` without a trailing space is a tag, not a heading.** `#Results`, `#1`, or a mid-line `#` (e.g. `C#`) silently becomes a tag. Write `# Heading` with a space, or escape it as `\#`.
