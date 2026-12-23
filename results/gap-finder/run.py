#!/usr/bin/env python3
"""Run gap-finder evals 2-5: new skill vs old skill vs no skill, blind-graded.
usage: python results/gap-finder/run.py OLD_SKILL_DIR OUT_DIR"""
import json, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

new = pathlib.Path(__file__).resolve().parents[2] / "skills/research-discovery/gap-finder"
old, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
evals = [e for e in json.loads((new / "evals/evals.json").read_text())["evals"] if "assertions" in e]


def body(d):
    text = (d / "SKILL.md").read_text().split("\n---\n", 1)[1]
    for ref in sorted(d.glob("references/*.md")):
        text += f"\n\n# File: references/{ref.name}\n\n{ref.read_text()}"
    return text


ARMS = {"new_skill": body(new), "old_skill": body(old), "without_skill": None}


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
