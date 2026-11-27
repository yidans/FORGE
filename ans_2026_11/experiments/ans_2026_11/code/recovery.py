#!/usr/bin/env python3
"""Mechanism-level recovery on synthetic networks.

  recovery.py --tag dev --prefix syn_dev_ --truth data/synthetic_truth_dev.csv --budgets 3,7,12
  recovery.py --root carc_results --tag syntest --prefix syn3_test_ --truth data/synthetic3_truth_test_n120.csv \
              --budgets 7,12 --by condition --max-replicate 6
Rows "<method>:stage1" score the first LLM candidate (origin llm_candidate1) whether or not it is usable.
A mechanism is a term family plus its attribute (decay values and diff variants are not distinguished).
"""
import argparse, csv, glob, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported

def mech(term: str) -> str:
    fam = term.split("(")[0]
    return fam + (":" + term.split('"')[1] if '"' in term else "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True); ap.add_argument("--prefix", required=True)
    ap.add_argument("--truth", required=True); ap.add_argument("--budgets", default="3,7,12")
    ap.add_argument("--by", default=None, help="extra truth column to split on, e.g. condition")
    ap.add_argument("--root", default=None, help="directory holding <tag>/ (default runs/<protocol>); e.g. carc_results")
    ap.add_argument("--max-replicate", type=int, default=None, help="keep replicates 1..n only (PROTOCOL 7a: 6)")
    a = ap.parse_args()
    root = (fe.EXP / a.root) if a.root else (fe.EXP / "runs" / fe.CONFIG["protocol_id"])
    truth = {r["network"]: r for r in csv.DictReader(open(fe.EXP / a.truth))}
    null_attrs = {}  # attributes never related to ties, per network
    runs = {}
    for p in sorted(glob.glob(str(root / a.tag / (a.prefix + "*") / "*" / "rep*" / "trajectory.jsonl"))):
        P = Path(p)
        if not (P.parent / "summary.json").exists(): continue
        net, method = P.parts[-4], P.parts[-3]
        if net not in truth: continue
        if a.max_replicate and int(truth[net]["replicate"]) > a.max_replicate: continue
        steps = [json.loads(l) for l in P.open()]
        grp = truth[net].get(a.by) if a.by else ""
        runs.setdefault((method, grp), []).append((net, steps))
        if steps and steps[0].get("origin") == "llm_candidate1":
            runs.setdefault((method + ":stage1", grp), []).append((net, steps))
    print(f"{'method':16s}{(a.by or ''):10s} b  runs exact  prec  recall  with_unrelated_attr  mean_terms")
    for (method, grp), items in sorted(runs.items()):
        for b in ([1] if method.endswith(":stage1") else [int(x) for x in a.budgets.split(",")]):
            n = ex = tp = fp = fn = bad = nt = 0
            for net, steps in items:
                tr = {mech(t.strip()) for t in truth[net]["true_terms"].split("|")}
                true_attrs = {m.split(":")[1] for m in tr if ":" in m}
                m = steps[0] if method.endswith(":stage1") else reported(steps, b); n += 1
                if m is None: fn += len(tr); continue
                got = {mech(t) for t in m["terms"]}
                ex += got == tr; tp += len(got & tr); fp += len(got - tr); fn += len(tr - got); nt += len(m["terms"])
                bad += any(":" in g and g.split(":")[1] not in true_attrs for g in got)
            print(f"{method:16s}{grp:10s}{b:2d} {n:5d} {ex:3d}/{n:<3d} {tp/max(1,tp+fp):.2f}  {tp/max(1,tp+fn):.2f}    {bad:3d}/{n:<3d}             {nt/max(1,n):.1f}")

if __name__ == "__main__":
    main()
