#!/usr/bin/env python3
"""Trigger test: which skill does the model call first?
usage: python results/apply-program-theme-extractor/run.py OUT.json NAME=GIT_REF_OR_WORKTREE ...
  e.g. old=3895654 new=worktree
Each arm is a throwaway project holding every repo skill, with only the theme
extractor's SKILL.md swapped. User-level skills are not loaded."""
import json, pathlib, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

repo = pathlib.Path(__file__).resolve().parents[2]
REL = "skills/academic-career/apply-program-theme-extractor/SKILL.md"
ME = "apply-program-theme-extractor"
Q = [  # (should_trigger, id, query)
    (1, "theme", "What is the theme of the EMAI Erasmus Mundus master in artificial intelligence? I only want to know about the programme itself."),
    (1, "call", "Here's a MSCA doctoral network call called TUMLUK. What does this call actually want?"),
    (1, "open", "Is the ELLIS PhD program's Tübingen track themed or open?"),
    (1, "silent-page", "The landing page of the BDMA Erasmus Mundus master doesn't say what they focus on. Can you work it out?"),
    (1, "list", "I saved these: BDMA, EMAI, EMLCT, EUMaster4HPC, CDE. What does each of them specialise in? No need to compare with me yet."),
    (1, "why-track", "I shortlisted the BDMA specialisation at UPC. Why should I choose this track?"),
    (1, "different", "What makes the EMLCT master different from other computational linguistics masters?"),
    (1, "graduate", "What kind of graduate does the VLIR-UOS statistics master scholarship want to produce?"),
    (1, "learn", "What will I actually learn in the EUMaster4HPC programme?"),
    (1, "why-para", "I need material for a 'why this programme' paragraph about the CDE Erasmus Mundus. What does the programme itself offer and claim?"),
    (1, "school", "What research does the EDMH doctoral school in Paris-Saclay select for?"),
    (1, "casual", "quick q, the DAAD EPOS list has like 8 cs-ish courses, which ones care about development vs pure research?"),
    (1, "policy", "What EU and national policy is behind the EMAI Erasmus Mundus call, and what does it mean for its theme?"),
    (0, "country-policy", "What is Germany's current national AI strategy?"),
    (0, "fit", "My background is spectral graph theory and GNNs. Does my profile match the EMAI programme's focus, or should I skip it?"),
    (0, "professor", "What is Professor Michael Bronstein working on right now? I want to email them."),
    (0, "sop", "Review my statement of purpose draft for the BDMA master and tell me what's weak."),
    (0, "interview", "I have an interview for the VLIR-UOS scholarship next week. Mock interview me."),
    (0, "shortlist", "Which PhD programmes and professors fit my interest in community detection?"),
    (0, "cv", "Look over my CV for the EMLCT application and grade my bullets."),
]


def project(ref):
    d = pathlib.Path(tempfile.mkdtemp())
    for f in (repo / "skills").rglob("SKILL.md"):
        shutil.copytree(f.parent, d / ".claude/skills" / f.parent.name)
    if ref != "worktree":
        text = subprocess.check_output(["git", "-C", str(repo), "show", f"{ref}:{REL}"], text=True)
        (d / ".claude/skills" / ME / "SKILL.md").write_text(text)
    return d


def one(job):
    (arm, cwd), (want, qid, q), i = job
    r = subprocess.run(
        ["claude", "-p", "--setting-sources", "project", "--strict-mcp-config", "--tools", "Skill",
         "--model", "sonnet", "--max-turns", "1", "--output-format", "stream-json", "--verbose"],
        input=q, capture_output=True, text=True, timeout=300, cwd=cwd)
    events = [json.loads(line) for line in r.stdout.splitlines() if line.startswith("{")]
    assert any(e.get("type") == "assistant" for e in events), (qid, r.stdout[-500:], r.stderr[-500:])
    called = [c["input"].get("skill") for e in events if e.get("type") == "assistant"
              for c in e["message"]["content"] if c.get("type") == "tool_use"]
    return {"arm": arm, "id": qid, "want": want, "run": i, "called": called[0] if called else None}


out = pathlib.Path(sys.argv[1])
arms = [(a.split("=")[0], project(a.split("=")[1])) for a in sys.argv[2:]]
with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(one, [(a, q, i) for a in arms for q in Q for i in (1, 2, 3)]))
out.write_text(json.dumps(res, indent=1))
names = [a for a, _ in arms]
print("query (want) | " + " | ".join(f"{n}: called extractor /3" for n in names) + " | others called")
for want, qid, _ in Q:
    rows = {n: [x for x in res if x["arm"] == n and x["id"] == qid] for n in names}
    others = {n: sorted({str(x["called"]) for x in rows[n] if x["called"] != ME}) for n in names}
    print(f"{qid} ({want}) | " + " | ".join(str(sum(x["called"] == ME for x in rows[n])) for n in names),
          "|", "; ".join(f"{n}={others[n]}" for n in names if others[n]))
for n in names:
    for want in (1, 0):
        xs = [x for x in res if x["arm"] == n and x["want"] == want]
        print(n, "should" if want else "should-not", "trigger:", sum(x["called"] == ME for x in xs), "/", len(xs))
