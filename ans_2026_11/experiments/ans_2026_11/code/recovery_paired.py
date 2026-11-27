#!/usr/bin/env python3
"""Synthetic test set (PROTOCOL 7a): exact mechanism recovery, Forge against each baseline on the same 60 networks,
and by generating model.  Description plus an exact McNemar test (the test was not pre-specified; added 2026-11-13).

Writes analysis/recovery_syntest.md (the recovery.py table is prepended by the caller).
"""
import argparse, collections, csv, glob, json, sys
from pathlib import Path
from scipy.stats import binomtest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
from recovery import mech

ap = argparse.ArgumentParser()
ap.add_argument("--truth", default="data/synthetic3_truth_test_n120.csv")   # 500-node set: data/synthetic3_truth_test_n500.csv
ap.add_argument("--max-replicate", type=int, default=6)
args = ap.parse_args()
ROOT = fe.EXP / "carc_results" / "syntest"
truth = {r["network"]: r for r in csv.DictReader(open(fe.EXP / args.truth)) if int(r["replicate"]) <= args.max_replicate}
BASE = ["stepwise", "hill_null", "rand_rand", "random", "tpe"]


def exact(net, method, b):
    ps = glob.glob(str(ROOT / net / method / "rep*" / "trajectory.jsonl"))
    if not ps or not Path(ps[0]).with_name("summary.json").exists():
        return None
    m = reported([json.loads(l) for l in open(ps[0])], b)
    tr = {mech(t.strip()) for t in truth[net]["true_terms"].split("|")}
    return bool(m) and {mech(t) for t in m["terms"]} == tr


CONDS = [c for c in ("con", "neu", "mis")   # description conditions under which Forge was run on this set
         if any(r["condition"] == c and exact(n, "forge3", 12) is not None for n, r in truth.items())]
out = ["", "## Exact recovery, Forge against each baseline on the same networks (neu description; exact McNemar test, not pre-specified)", "",
       "| b | baseline | networks | both exact | only Forge | only baseline | neither | p |", "|---|---|---|---|---|---|---|---|"]
neu = sorted(n for n, r in truth.items() if r["condition"] == "neu")
for b in (7, 12):
    for m in BASE:
        c = collections.Counter()
        for net in neu:
            f, g = exact(net, "forge3", b), exact(net, m, b)
            if f is None or g is None:
                continue
            c[(f, g)] += 1
        n10, n01 = c[(True, False)], c[(False, True)]
        p = binomtest(n10, n10 + n01, 0.5).pvalue if n10 + n01 else 1.0
        out.append(f"| {b} | {m} | {sum(c.values())} | {c[(True, True)]} | {n10} | {n01} | {c[(False, False)]} | {p:.4f} |")
out += ["", "## Exact recovery by generating model, b = 12", "",
        "| generating model | true terms | " + " | ".join(f"Forge {c}" for c in CONDS) + " | " + " | ".join(BASE) + " |",
        "|---|---|" + "---|" * (len(CONDS) + len(BASE))]
settings = sorted({r["setting"] for r in truth.values()}, key=lambda s: len(next(r for r in truth.values() if r["setting"] == s)["true_terms"]))
for s in settings:
    def count(cond, method):
        v = [exact(n, method, 12) for n, r in truth.items() if r["setting"] == s and r["condition"] == cond]
        return f"{sum(bool(x) for x in v)}/{len(v)}"
    k = len(next(r for r in truth.values() if r["setting"] == s)["true_terms"].split("|"))
    out.append(f"| {s} | {k} | " + " | ".join(count(c, "forge3") for c in CONDS) + " | " + " | ".join(count("neu", m) for m in BASE) + " |")
print("\n".join(out))
