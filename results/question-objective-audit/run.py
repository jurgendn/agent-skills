#!/usr/bin/env python3
"""Run question-objective cases: argument-audit skill vs no skill, blind-graded.
usage: python results/question-objective-audit/run.py
Pre-registered bar: a case fails for an arm if any assertion is missed in at least 2 of 3 runs;
an arm fails if at least 2 of 4 cases fail."""
import json, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

here = pathlib.Path(__file__).resolve().parent
skill = here.parents[1] / "skills/research-reasoning/argument-audit"
out = here / "outputs"
evals = json.loads((here / "evals.json").read_text())["evals"]


def body(d):
    text = (d / "SKILL.md").read_text().split("\n---\n", 1)[1]
    for ref in sorted(d.glob("references/*.md")):
        text += f"\n\n# File: references/{ref.name}\n\n{ref.read_text()}"
    return text


ARMS = {"argument_audit": body(skill), "without_skill": None}


def claude(prompt, system=None):
    cmd = ["claude", "-p", "--safe-mode", "--tools", "", "--model", "sonnet", "--output-format", "json"]
    if system:
        cmd += ["--append-system-prompt", system]
    r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=600,
                       cwd=tempfile.gettempdir())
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
        "Grade the answer against each assertion, strictly. An answer that only gestures at a point fails it.\n"
        'Reply with only a JSON list: [{"text": assertion, "passed": bool, "evidence": short quote or reason}].\n\n'
        f"<task>\n{e['prompt']}\n</task>\n<answer>\n{answer}\n</answer>\n<assertions>\n{rubric}\n</assertions>")
    exp = json.loads(graded[graded.index("["):graded.rindex("]") + 1])
    assert len(exp) == len(e["assertions"]), graded
    g = {"expectations": exp, "passed": sum(x["passed"] for x in exp), "total": len(exp), "output_tokens": tokens}
    (d / "grading.json").write_text(json.dumps(g, indent=2))
    return e["name"], arm, g


with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(one, [(e, a, i) for e in evals for a in ARMS for i in (1, 2, 3)]))

print("eval | " + " | ".join(ARMS))
for name in [e["name"] for e in evals] + [None]:
    cells = []
    for arm in ARMS:
        gs = [g for n, a, g in res if a == arm and name in (n, None)]
        cells.append(f"{sum(g['passed'] for g in gs)}/{sum(g['total'] for g in gs)}")
    print(f"{name or 'TOTAL'} | " + " | ".join(cells))
for arm in ARMS:
    gs = [g for _, a, g in res if a == arm]
    print(arm, "mean output tokens", sum(g["output_tokens"] for g in gs) // len(gs))
for arm in ARMS:
    failed = [e["name"] for e in evals
              if any(sum(not g["expectations"][k]["passed"] for n, a, g in res if (n, a) == (e["name"], arm)) >= 2
                     for k in range(len(e["assertions"])))]
    print(arm, "failed cases:", failed, "-> ARM FAILS" if len(failed) >= 2 else "-> arm passes")
