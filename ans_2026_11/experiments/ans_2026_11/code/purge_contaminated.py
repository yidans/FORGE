#!/usr/bin/env python3
"""Delete runs in which any LLM call failed for transport/credit reasons, so they are rerun from scratch.

  purge_contaminated.py RUNS_DIR [--apply]      e.g. runs/ans-p5
Successful completions inside a purged run are discarded too: a rerun must not mix answers obtained
before and after a failure in one trajectory.
"""
import json, shutil, sys
from pathlib import Path
root, apply = Path(sys.argv[1]), "--apply" in sys.argv
bad = {}
for call in root.glob("*/*/*/rep*/llm_calls/*.json"):
    d = json.loads(call.read_text())
    if d.get("content") is None or d.get("error") == "no successful response":
        run = call.parent.parent
        bad[run] = bad.get(run, 0) + 1
by_tag = {}
for run in bad:
    by_tag[run.parts[-4]] = by_tag.get(run.parts[-4], 0) + 1
print("contaminated runs by tag:", dict(sorted(by_tag.items())), "| total", len(bad))
if apply:
    for run in bad:
        shutil.rmtree(run)
    print("deleted", len(bad), "run directories")
