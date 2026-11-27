#!/usr/bin/env python3
"""Experiment A (PROTOCOL change log 2026-11-17 11:44 and 22:25): the frozen Forge pipeline with Claude Sonnet 5.5
instead of GPT-5.4.  Prompts, flow, budgets and evaluation are unchanged; only the language model differs.

  report_sonnet.py [--out analysis/report_sonnet55.md]

Nothing is refitted and no table is redefined:
  (i)  synthetic test set (n = 120, condition neu, replicates 01-06, 60 networks, one run per model): mechanism-level
       recovery with the definitions of recovery.py, paired between the two models on the same networks;
  (ii) ten test networks: section_b of report.py (the main-table algorithm, S_eval-L), with the Forge column taken
       from Sonnet's runs 1-3, and again from GPT-5.4's runs 1-3; the baselines keep their five runs.
The closing statement follows mechanically from the rule written down before the runs (11:44) and the details fixed
before this script first touched the data (22:25).
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import report as R  # noqa: E402
from analyze import reported  # noqa: E402
from recovery import mech  # noqa: E402

ROOT = fe.EXP / "carc_results"
TRUTH = fe.EXP / "data" / "synthetic3_truth_test_n120.csv"
MODELS = [("GPT-5.4", "syntest", "main"), ("Sonnet 5.5", "sonnet55", "sonnet55")]   # name, tag of synthetic runs, tag of test runs
KINDS = [("stage1", "Stage I, first candidate"), (7, "reported model, 7 fits"), (12, "reported model, 12 fits")]
TOL = 4          # 7b tolerance scaled to 60 networks (11:44): a difference of at most 4 exact recoveries is "not distinguishable"
REPS = (1, 2, 3)


def read(path):
    return [json.loads(line) for line in open(path)]


# ----------------------------------------------------------------------------------------------- synthetic
def syn_scores(tag, truth):
    """network -> kind -> dict(exact, tp, fp, fn, unrelated, none)."""
    out = {}
    for net, row in truth.items():
        paths = [p for p in sorted(glob.glob(str(ROOT / tag / net / R.FORGE / "rep*" / "trajectory.jsonl")))
                 if Path(p).with_name("summary.json").exists()]
        assert len(paths) == 1, (tag, net, paths)
        steps = read(paths[0])
        tr = {mech(t.strip()) for t in row["true_terms"].split("|")}
        true_attrs = {m.split(":")[1] for m in tr if ":" in m}
        out[net] = {}
        for kind, _ in KINDS:
            if kind == "stage1":
                assert steps[0].get("origin") == "llm_candidate1", (tag, net, steps[0].get("origin"))
                model = steps[0]
            else:
                model = reported(steps, kind)
            got = {mech(t) for t in model["terms"]} if model else set()
            out[net][kind] = {"exact": bool(model) and got == tr, "tp": len(got & tr), "fp": len(got - tr), "fn": len(tr - got),
                              "unrelated": any(":" in g and g.split(":")[1] not in true_attrs for g in got), "none": model is None}
    return out


def unusable_calls(tag, nets):
    total = bad = 0
    for net in nets:
        for k in REPS if tag in ("main", "sonnet55") and not net.startswith("syn3_") else (1,):
            for p in glob.glob(str(ROOT / tag / net / R.FORGE / f"rep{k}" / "llm_calls" / "*.json")):
                total += 1
                bad += json.load(open(p)).get("parsed") is None
    return bad, total


def mcnemar(only_a, only_b):
    from scipy.stats import binomtest
    return 1.0 if only_a + only_b == 0 else float(binomtest(min(only_a, only_b), only_a + only_b, 0.5, alternative="two-sided").pvalue)


def synthetic(say):
    truth = {r["network"]: r for r in csv.DictReader(open(TRUTH)) if r["condition"] == "neu" and int(r["replicate"]) <= 6}
    assert len(truth) == 60, len(truth)
    sc = {name: syn_scores(tag, truth) for name, tag, _ in MODELS}
    (a, _, _), (b, _, _) = MODELS
    say("## (i) Synthetic test set: 60 networks (n = 120, condition `neu`, replicates 01–06), one run per model")
    say()
    say("Mechanism-level recovery as in `recovery.py`: a mechanism is a term family plus its attribute; a recovery is exact when the "
        "set of mechanisms in the model equals the set used to generate the network.")
    say()
    say(f"| model scored | exact, {a} | exact, {b} | both | only {a} | only {b} | neither | exact McNemar p | difference (≤ {TOL} = not distinguishable) |")
    say("|---|---|---|---|---|---|---|---|---|")
    verdict = {}
    for kind, label in KINDS:
        xa = {n: sc[a][n][kind]["exact"] for n in truth}
        xb = {n: sc[b][n][kind]["exact"] for n in truth}
        both = sum(xa[n] and xb[n] for n in truth); oa = sum(xa[n] and not xb[n] for n in truth)
        ob = sum(xb[n] and not xa[n] for n in truth); neither = len(truth) - both - oa - ob
        diff = (both + ob) - (both + oa)
        verdict[kind] = diff
        word = "not distinguishable" if abs(diff) <= TOL else (f"{b} better" if diff > 0 else f"{b} worse")
        say(f"| {label} | {both + oa}/60 | {both + ob}/60 | {both} | {oa} | {ob} | {neither} | {mcnemar(oa, ob):.3f} | {diff:+d} ({word}) |")
    say()
    say("| model scored | language model | precision | recall | runs with a term on an attribute unrelated to ties | mean number of terms | no reported model |")
    say("|---|---|---|---|---|---|---|")
    for kind, label in KINDS:
        for name, tag, _ in MODELS:
            rows = [sc[name][n][kind] for n in truth]
            tp, fp, fn = (sum(r[k] for r in rows) for k in ("tp", "fp", "fn"))
            say(f"| {label} | {name} | {tp / max(1, tp + fp):.2f} | {tp / max(1, tp + fn):.2f} | {sum(r['unrelated'] for r in rows)}/60 | "
                f"{(tp + fp) / 60:.1f} | {sum(r['none'] for r in rows)}/60 |")
    say()
    settings = sorted({r["setting"] for r in truth.values()})
    say("Exact recovery of the reported model at 12 fits, by generating model (6 networks each; description only):")
    say()
    say("| generating model | " + " | ".join(name for name, _, _ in MODELS) + " |")
    say("|---|---|---|")
    for s in settings:
        nets = [n for n, r in truth.items() if r["setting"] == s]
        say(f"| {s} | " + " | ".join(f"{sum(sc[name][n][12]['exact'] for n in nets)}/{len(nets)}" for name, _, _ in MODELS) + " |")
    say()
    say("Answers that could not be parsed, synthetic runs: " + "; ".join(
        "{} {}/{} calls".format(name, *unusable_calls(tag, truth)) for name, tag, _ in MODELS) + ".")
    say()
    return verdict


# ----------------------------------------------------------------------------------------------- test networks
def forge_loader(tag, orig):
    def load(net, method):
        if method != R.FORGE:
            return orig(net, method)
        return [read(d / "trajectory.jsonl") for d in (ROOT / tag / net / method / f"rep{k}" for k in REPS) if (d / "summary.json").exists()]
    return load


def direction(rep, b):
    """Per baseline: scored networks, Forge better / equal / worse, and whether Forge is better on more than half of them."""
    cols = [R.FORGE] + R.BASELINES
    tables = {net: rep.ranks(net, b, cols) for net in R.TEST}
    scored = [n for n in R.TEST if tables[n][1]]
    out = {}
    for m in R.BASELINES:
        d = [tables[n][0][m] - tables[n][0][R.FORGE] for n in scored]
        w, l = sum(x > 0 for x in d), sum(x < 0 for x in d)
        out[m] = {"n": len(scored), "win": w, "tie": len(d) - w - l, "loss": l, "majority": w > len(scored) / 2}
    adq = sum(bool(v and v["eligible"] and v["adequate"]) for n in R.TEST for v in (rep.view(n, reported(s, b)) for s in R.load_runs(n, R.FORGE)))
    runs = sum(len(R.load_runs(n, R.FORGE)) for n in R.TEST)
    return out, adq, runs


def test_networks(say):
    orig_loader, orig_name = R.load_runs, R.NAMES[R.FORGE]
    say("## (ii) Ten test networks: main-table algorithm (adequacy-then-BIC mean rank, S_eval-L), Forge runs 1–3 against five runs of each baseline")
    say()
    say("Each table is produced by `section_b` of `report.py`. Only the Forge column changes: three runs of the named language model. "
        "With three runs instead of five these tables are a description, not a replacement of the main table.")
    say()
    dirs, missing = {}, {}
    try:
        for name, _, tag in MODELS:
            R.load_runs, R.NAMES[R.FORGE] = forge_loader(tag, orig_loader), f"Forge ({name}, runs 1–3)"
            rep = R.Report("long")
            for b in (12, 7):
                rep.section_b(R.TEST, b, f"Forge with {name}, runs 1–3")
                dirs[(name, b)] = direction(rep, b)
            missing[name] = set(rep.missing_keys)
            for line in rep.lines:
                say(line)
            say("Answers that could not be parsed, test-network runs 1–3: {} {}/{} calls.".format(name, *unusable_calls(tag, R.TEST)))
            say()
            if missing[name]:
                say(f"WARNING: {len(missing[name])} reported models of this block have no complete S_eval-L record and count as unusable "
                    f"(networks: {', '.join(sorted({n for n, _ in missing[name]}))}).")
                say()
    finally:
        R.load_runs, R.NAMES[R.FORGE] = orig_loader, orig_name
    (a, _, _), (b_, _, _) = MODELS
    for b in (12, 7):
        say(f"**Direction against each baseline, {b} fits" + (" (the report point of the main table; used for the statement below)" if b == 12 else " (shown for completeness)") + "**")
        say()
        say(f"| baseline | {a}: scored networks, better / equal / worse | {a}: better on more than half | {b_}: scored networks, better / equal / worse | {b_}: better on more than half | same |")
        say("|---|---|---|---|---|---|")
        for m in R.BASELINES:
            x, y = dirs[(a, b)][0][m], dirs[(b_, b)][0][m]
            say(f"| {R.NAMES[m]} | {x['n']}: {x['win']} / {x['tie']} / {x['loss']} | {'yes' if x['majority'] else 'no'} | "
                f"{y['n']}: {y['win']} / {y['tie']} / {y['loss']} | {'yes' if y['majority'] else 'no'} | {'yes' if x['majority'] == y['majority'] else 'NO'} |")
        say()
        say(f"Adequate reported models at {b} fits: " + "; ".join(f"{name} {dirs[(name, b)][1]}/{dirs[(name, b)][2]}" for name, _, _ in MODELS) + ".")
        say()
    same = {m: dirs[(a, 12)][0][m]["majority"] == dirs[(b_, 12)][0][m]["majority"] for m in R.BASELINES}
    return same, missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    lines = []
    say = lambda text="": lines.append(text)   # noqa: E731
    say("# Robustness to the language model: Forge with Claude Sonnet 5.5 (experiment A)")
    say()
    say("Decided on 2026-11-17, after the results of the GPT-5.4 version on all test data had been seen (PROTOCOL change log 2026-11-17 11:44). "
        "Sonnet 5.5 was the runner-up of the model-selection rule (7b) and had not been run on any test data before. The frozen pipeline was "
        "used without any change to prompts or flow. Scope, analysis and the rule for the closing statement were written down before the runs; "
        "the remaining details (which report point decides, how the three synthetic measures combine) were fixed before this script was first run. "
        "The GPT-5.4 version remains the main result of the paper.")
    say()
    verdict = synthetic(say)
    same, missing = test_networks(say)
    syn_ok = all(d >= -TOL for d in verdict.values())
    dir_ok = all(same.values())
    say("## Statement required by the pre-specified rule")
    say()
    say(f"- Synthetic recovery not distinguishable or better on all three measures: **{'yes' if syn_ok else 'no'}** "
        f"(differences Sonnet − GPT-5.4 in exact recoveries: " + ", ".join(f"{label} {verdict[k]:+d}" for k, label in KINDS) + f"; tolerance {TOL}).")
    say(f"- Same direction against all five baselines at 12 fits: **{'yes' if dir_ok else 'no'}**"
        + ("" if dir_ok else " (differs for: " + ", ".join(R.NAMES[m] for m, ok in same.items() if not ok) + ")") + ".")
    say()
    if any(missing.values()):
        say("**No statement is made yet: some reported models have no complete S_eval-L record (see the warnings above).**")
    elif syn_ok and dir_ok:
        say("**Both conditions hold: the main conclusions do not depend on GPT-5.4 having been the selected model.** "
            "Three runs per network; this is a descriptive comparison, not a new main result.")
    else:
        say("**The conditions do not both hold, so robustness to the language model is not claimed;** the tables above show where the two versions differ.")
    say()
    text = "\n".join(lines) + "\n"
    if a.out:
        (fe.EXP / a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
