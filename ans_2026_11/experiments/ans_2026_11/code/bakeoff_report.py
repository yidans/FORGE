#!/usr/bin/env python3
"""Model selection table (PROTOCOL 7b). Development data only.

  bakeoff_report.py RESULTS_DIR METHOD      RESULTS_DIR contains bake_<alias>/<network>/<method>/rep*/...
"""
import csv, glob, json, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported

root, method = Path(sys.argv[1]), sys.argv[2]
truth = {r["network"]: r for r in csv.DictReader(open(fe.EXP / "data" / "synthetic3_truth_dev_n120.csv"))}
mech = lambda t: t.split("(")[0] + (":" + t.split('"')[1] if '"' in t else "")
rows = []
for d in sorted(root.glob("bake_*")):
    alias = d.name[5:]
    syn = {"n": 0, "exact7": 0, "exact12": 0, "unrel12": 0, "by": {}}
    real = {"n": 0, "adq7": 0, "bic7": {}}
    stalled = errors = calls = 0
    cost = 0.0
    done = 0
    for sp in sorted(d.glob(f"*/{method}/rep*/summary.json")):
        s = json.loads(sp.read_text()); done += 1
        net = sp.parts[-4]
        steps = [json.loads(l) for l in (sp.parent / "trajectory.jsonl").open()] if (sp.parent / "trajectory.jsonl").exists() else []
        cost += s.get("llm_cost_usd") or 0; calls += s.get("llm_calls") or 0
        stalled += any("stopped" in n or "error" in n for n in s.get("notes", []))
        for c in (sp.parent / "llm_calls").glob("*.json"):
            errors += json.loads(c.read_text()).get("error") is not None
        if net in truth:
            tr = {mech(t.strip()) for t in truth[net]["true_terms"].split("|")}
            ta = {m.split(":")[1] for m in tr if ":" in m}
            syn["n"] += 1
            cond = truth[net]["condition"]; b = syn["by"].setdefault(cond, [0, 0])
            b[1] += 1
            for budget in (7, 12):
                m = reported(steps, budget)
                got = {mech(t) for t in m["terms"]} if m else set()
                ok = got == tr
                syn[f"exact{budget}"] += ok
                if budget == 7: b[0] += ok
                if budget == 12: syn["unrel12"] += any(":" in g and g.split(":")[1] not in ta for g in got)
        else:
            real["n"] += 1
            m = reported(steps, 7)
            if m and m.get("adequate"):
                real["adq7"] += 1
                real["bic7"].setdefault(net, []).append(m["bic"])
    rows.append((alias, done, syn, real, stalled, errors, calls, cost))
print(f"{'model':13s} runs | syn exact@7  (con/neu/mis)   exact@12  unrelated@12 | real adequate@7  median BIC (glasgow/krackhardt) | stalled  bad replies  cost")
for alias, done, syn, real, stalled, errors, calls, cost in rows:
    by = "/".join(f"{syn['by'].get(c, [0, 0])[0]}" for c in ("con", "neu", "mis"))
    bic = "/".join(f"{st.median(real['bic7'][n]):.0f}" if real["bic7"].get(n) else "-" for n in ("glasgow_s50", "krackhardt"))
    print(f"{alias:13s} {done:3d}  |   {syn['exact7']:2d}/{syn['n']:<2d}      ({by:8s})      {syn['exact12']:2d}/{syn['n']:<2d}     {syn['unrel12']:2d}/{syn['n']:<2d}     |     {real['adq7']}/{real['n']}           {bic:10s}                |   {stalled:2d}      {errors:3d}/{calls:<4d}   ${cost:.2f}")
