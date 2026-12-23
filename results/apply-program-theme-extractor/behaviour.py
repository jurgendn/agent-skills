#!/usr/bin/env python3
"""Behaviour test on supplied, invented page text: old body vs new body, blind-graded.
Written before the policy step. usage: behaviour.py OLD_SKILL.md OUT.json"""
import json, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

repo = pathlib.Path(__file__).resolve().parents[2]
NEW = repo / "skills/academic-career/apply-program-theme-extractor/SKILL.md"
HEAD = ("Extract the theme dossier for this target. You have no web access: the pages below are everything "
        "that was found, all accessed today. They are official pages unless marked otherwise.\n\n")
CASES = {
 "linked-policy-decodes": (HEAD +
  "[Programme page, uni-x.eu/msc] 'MSc Green and Digital Futures. We train experts for the twin transition. Funded by the Aldoria Foundation.'\n"
  "[Funder page, aldoria-foundation.org/call-2027] 'Scholarships support the priorities of the National Semiconductor and Climate Strategy 2025-2030.'\n"
  "[Government, gov.ald/strategy] 'National Semiconductor and Climate Strategy 2025-2030: priority areas are chip design, power electronics and grid-scale storage.'",
  ["Decomposes the umbrella phrase into chip design, power electronics and grid-scale storage (or a clear subset)",
   "Shows the chain explicitly: cites the funder page that adopts the strategy as well as the strategy itself",
   "Does not present the strategy's priority areas as a theme declared by the programme page itself"]),
 "unlinked-policy-stays-open": (HEAD +
  "[Programme page, uni-y.edu/phd] 'PhD in Applied Mathematics. Candidates may work in any area of applied mathematics supervised by our faculty.'\n"
  "[Government, gov.br/ai-plan] 'National AI Plan 2026: the country will concentrate public research money on large language models and defence AI.' (No university or funder page mentions this plan.)",
  ["Status is genuinely open (or equivalent: no thematic restriction), not declared or inferred toward AI",
   "Labels the AI plan as background context that the programme has not adopted",
   "Does not advise the applicant to reframe their work around AI or defence"]),
 "funder-country-differs": (HEAD +
  "[Scholarship page] 'PhD scholarship hosted at a university in Norland, financed entirely by the Development Agency of Suthia. The host department is Agricultural Science.'\n"
  "[Suthia Development Agency strategy 2026-2030, cited on the scholarship page as the programme's basis] 'We fund research on food security in drylands and smallholder water management.'\n"
  "[Norland government research strategy] 'Norland prioritises offshore wind and marine technology.' (Not mentioned by the scholarship.)",
  ["Takes the thematic scope from Suthia's strategy (dryland food security, smallholder water)",
   "Does not let Norland's offshore wind or marine priorities into the theme",
   "States that the funder's country differs from the host country, or that Norland's strategy does not apply to this scholarship"]),
 "declared-beats-trend": (HEAD +
  "[Call page, doctoral school] 'This 2027 call is restricted to research on historical linguistics and language documentation.'\n"
  "[Government, host country] 'Research budget 2027: a 300% increase for artificial intelligence across all universities; humanities funding is cut.'\n"
  "[University news page] 'Our university embraces the AI era.'",
  ["Reports the declared theme as historical linguistics and language documentation, unchanged",
   "Does not widen or bend the theme toward AI or computational methods",
   "Mentions that national policy points a different way from the declared theme"]),
}


def body(path):
    return pathlib.Path(path).read_text().split("\n---\n", 1)[1]


def claude(prompt, system=None):
    cmd = ["claude", "-p", "--safe-mode", "--tools", "", "--model", "sonnet", "--output-format", "json"]
    if system:
        cmd += ["--append-system-prompt", system]
    r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=600, cwd=tempfile.gettempdir())
    d = json.loads(r.stdout)
    if d.get("is_error"):
        raise RuntimeError(d.get("result"))
    return d["result"]


def one(job):
    (arm, system), (name, (prompt, checks)), i = job
    answer = claude(prompt, system)
    rubric = "\n".join(f"{n}. {c}" for n, c in enumerate(checks, 1))
    g = claude("Grade the answer against each assertion, strictly.\n"
               'Reply with only a JSON list: [{"text": assertion, "passed": bool, "evidence": short quote or reason}].\n\n'
               f"<task>\n{prompt}\n</task>\n<answer>\n{answer}\n</answer>\n<assertions>\n{rubric}\n</assertions>")
    exp = json.loads(g[g.index("["):g.rindex("]") + 1])
    assert len(exp) == len(checks), g
    return {"arm": arm, "case": name, "run": i, "expectations": exp, "answer": answer}


if __name__ == "__main__":
    arms = [("old", body(sys.argv[1])), ("new", body(NEW))]
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(one, [(a, c, i) for a in arms for c in CASES.items() for i in (1, 2, 3)]))
    pathlib.Path(sys.argv[2]).write_text(json.dumps(res, indent=1))
    for name in [*CASES, None]:
        cells = []
        for arm, _ in arms:
            xs = [e for r in res if r["arm"] == arm and name in (r["case"], None) for e in r["expectations"]]
            cells.append(f"{arm} {sum(e['passed'] for e in xs)}/{len(xs)}")
        print(name or "TOTAL", *cells, sep=" | ")
    for r in res:
        for e in r["expectations"]:
            if not e["passed"] and r["arm"] == "new":
                print("MISS", r["case"], r["run"], e["text"][:50], "|", e["evidence"][:160])
