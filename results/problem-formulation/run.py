#!/usr/bin/env python3
"""problem-formulation: skill vs no skill, blind-graded.
usage: python -I results/problem-formulation/run.py dev|heldout
Bar, fixed before the first run and judged on held-out cases only: the skill passes at least 3 more of the
30 justification assertions than no skill, and passes no fewer assertions than no skill on either control."""
import json, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

root = pathlib.Path(__file__).resolve().parents[2]
skill = root / "skills/research-discovery/problem-formulation"
group = sys.argv[1]
out = pathlib.Path(__file__).resolve().parent / "outputs" / group
evals = [e for e in json.loads((skill / "evals/evals.json").read_text())["evals"] if e["group"] == group]
RUNS = range(1, 4 if group == "dev" else 6)
ARMS = {"with_skill": (skill / "SKILL.md").read_text().split("\n---\n", 1)[1], "without_skill": None}


def claude(prompt, system=None):
    cmd = ["claude", "-p", "--safe-mode", "--tools", "", "--model", "sonnet", "--output-format", "json"]
    if system:
        cmd += ["--append-system-prompt", system]
    r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=600, cwd=tempfile.gettempdir())
    d = json.loads(r.stdout)
    if d.get("is_error"):
        raise RuntimeError(d.get("result"))
    return d["result"], d["usage"]["output_tokens"]


def one(job):
    e, arm, i = job
    d = out / f"eval-{e['id']}-{e['name']}" / arm / f"run-{i}"
    d.mkdir(parents=True, exist_ok=True)
    answer, tokens = claude(e["prompt"], ARMS[arm])
    (d / "answer.md").write_text(answer)
    rubric = "\n".join(f"{n}. {a}" for n, a in enumerate(e["assertions"], 1))
    graded, _ = claude(
        "Grade the answer against each assertion, strictly. An answer that only gestures at a point fails it. "
        "Grade content, not layout or tables.\n"
        'Reply with only a JSON list: [{"text": assertion, "passed": bool, "evidence": short quote or reason}].\n\n'
        f"<task>\n{e['prompt']}\n</task>\n<answer>\n{answer}\n</answer>\n<assertions>\n{rubric}\n</assertions>")
    exp = json.loads(graded[graded.index("["):graded.rindex("]") + 1])
    assert len(exp) == len(e["assertions"]), graded
    g = {"expectations": exp, "passed": sum(x["passed"] for x in exp), "total": len(exp), "output_tokens": tokens}
    (d / "grading.json").write_text(json.dumps(g, indent=2))
    return e["name"], arm, g


with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(one, [(e, a, i) for e in evals for a in ARMS for i in RUNS]))

print("case | " + " | ".join(ARMS))
for name in [e["name"] for e in evals] + [None]:
    cells = []
    for arm in ARMS:
        gs = [g for n, a, g in res if a == arm and name in (n, None)]
        cells.append(f"{sum(g['passed'] for g in gs)}/{sum(g['total'] for g in gs)}")
    print(f"{name or 'TOTAL'} | " + " | ".join(cells))
just = {e["name"]: e["justification_assertions"] for e in evals}
for arm in ARMS:
    mine = [(n, g) for n, a, g in res if a == arm]
    print(arm, "justification", sum(g["expectations"][k]["passed"] for n, g in mine for k in just[n]),
          "/", sum(len(just[n]) for n, g in mine),
          "| mean output tokens", sum(g["output_tokens"] for n, g in mine) // len(mine))
for n, a, g in res:
    for x in g["expectations"]:
        if not x["passed"]:
            print("FAIL", n, a, "|", x["text"][:60], "|", x["evidence"][:240])
