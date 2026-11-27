#!/usr/bin/env python3
"""Synthetic test set (120 nodes, replicates 01-06, neu): recovery against the number of fits
(PROTOCOL change log 2026-11-16).

  1. the five baselines with 50 fits (tag syntest50) against Forge with 7 and 12 fits (tag syntest);
  2. stepwise without a binding budget (tag syntest_stepfull): fits used when it stops, recovery as a function of the
     number of fits, and the number of fits at which it first reaches Forge's exact-recovery counts;
  3. the ablation arm llm_rand (LLM Stage I + random edits; tag syntest) against Forge and against random local search.

Definitions as in recovery.py: a mechanism is a term family plus its attribute; the reported model at b fits is the one
the run has selected after its first b fits (a run that stopped earlier keeps its last selection).
Writes analysis/recovery_syntest_budget.md.  Reads <root>/<tag>/..., default root carc_results.
"""
import argparse, csv, glob, json, math, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported
from recovery import mech

ap = argparse.ArgumentParser()
ap.add_argument("--root", default="carc_results")
A = ap.parse_args()
ROOT = fe.EXP / A.root
TRUTH = {r["network"]: r for r in csv.DictReader(open(fe.EXP / "data" / "synthetic3_truth_test_n120.csv"))
         if int(r["replicate"]) <= 6 and r["condition"] == "neu"}
NAMES = {**R.NAMES, "llm_rand": "LLM start + random edits", "forge3:stage1": "Forge, first Stage I candidate"}


def pf(p):
    return "< 0.0001" if p < 0.0001 else f"{p:.4f}"


def load(tag, method):
    """network -> steps, for the 60 networks."""
    out = {}
    for p in sorted(glob.glob(str(ROOT / tag / "syn3_test_*" / method / "rep1" / "trajectory.jsonl"))):
        P = Path(p)
        if P.parts[-4] in TRUTH and (P.parent / "summary.json").exists():
            out[P.parts[-4]] = [json.loads(l) for l in P.open()]
    return out


def truth_set(net):
    return {mech(t.strip()) for t in TRUTH[net]["true_terms"].split("|")}


def model_at(steps, b):
    return steps[0] if b == "stage1" else reported(steps, b)


def exact(net, steps, b):
    m = model_at(steps, b)
    return bool(m) and {mech(t) for t in m["terms"]} == truth_set(net)


def score(runs, b):
    n = ex = tp = fp = fn = bad = nt = 0
    for net, steps in runs.items():
        tr = truth_set(net)
        true_attrs = {m.split(":")[1] for m in tr if ":" in m}
        m = model_at(steps, b)
        n += 1
        if m is None:
            fn += len(tr)
            continue
        got = {mech(t) for t in m["terms"]}
        ex += got == tr; tp += len(got & tr); fp += len(got - tr); fn += len(tr - got); nt += len(m["terms"])
        bad += any(":" in g and g.split(":")[1] not in true_attrs for g in got)
    return {"n": n, "exact": ex, "prec": tp / max(1, tp + fp), "rec": tp / max(1, tp + fn), "bad": bad, "terms": nt / max(1, n)}


def row(name, b, s, extra=""):
    return (f"| {name} | {b} | {s['n']} | {s['exact']}/{s['n']} | {s['prec']:.2f} | {s['rec']:.2f} | {s['bad']}/{s['n']} | "
            f"{s['terms']:.1f} |{extra}")


def mcnemar(a_runs, a_b, b_runs, b_b):
    nets = sorted(set(a_runs) & set(b_runs))
    both = only_a = only_b = neither = 0
    for net in nets:
        x, y = exact(net, a_runs[net], a_b), exact(net, b_runs[net], b_b)
        both += x and y; only_a += x and not y; only_b += y and not x; neither += (not x) and (not y)
    n, k = only_a + only_b, min(only_a, only_b)
    p = min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0
    return len(nets), both, only_a, only_b, neither, p


HEAD = ["| method | fits | runs | exact recovery | precision | recall | with an unrelated attribute | terms per model |", "|---|---|---|---|---|---|---|---|"]


def main():
    forge = load("syntest", R.FORGE)
    out = ["# Synthetic test set: recovery against the number of fits (120 nodes, replicates 01-06, neu description)", "",
           "Search-time reported model, as in `recovery_syntest.md`. Forge was run with 12 fits only; the baselines here "
           "have up to 50. Exact recovery = the reported model has exactly the mechanisms of the generating model.", ""]
    fs = {b: score(forge, b) for b in (7, 12)}

    # ---------------- 1. baselines with 50 fits ----------------
    out += ["## 1. Baselines with 50 fits", ""]
    b50 = {m: load("syntest50", m) for m in R.BASELINES}
    if not any(b50.values()):
        out += ["Not run yet.", ""]
    else:
        out += HEAD + [row("Forge", b, fs[b]) for b in (7, 12)]
        for m in R.BASELINES:
            for b in (7, 12, 25, 50):
                out.append(row(NAMES[m], b, score(b50[m], b)))
        out.append("")
        # the 50-fit runs must start with the fits of the 12-fit runs
        same = total = 0
        for m in R.BASELINES:
            old = load("syntest", m)
            for net in set(old) & set(b50[m]):
                total += 1
                same += [s["spec_hash"] for s in old[net][:12]] == [s["spec_hash"] for s in b50[m][net][:12]]
        used = {m: [len(s) for s in b50[m].values()] for m in R.BASELINES}
        out += [f"Check: in {same} of {total} runs the first 12 fits are the same specifications as in the 12-fit runs of the main table. "
                "Fits actually used (median, minimum): " + "; ".join(f"{NAMES[m]} {st.median(used[m]):.0f}, {min(used[m])}" for m in R.BASELINES if used[m]) + ".", "",
                "Exact recovery, Forge with 12 fits against each baseline with 12, 25 and 50 fits, same networks (exact McNemar test; not pre-specified):", "",
                "| baseline | baseline fits | networks | both exact | only Forge (12 fits) | only baseline | neither | p |", "|---|---|---|---|---|---|---|---|"]
        for m in R.BASELINES:
            for b in (12, 25, 50):
                n, both, a, c, neither, p = mcnemar(forge, 12, b50[m], b)
                out.append(f"| {NAMES[m]} | {b} | {n} | {both} | {a} | {c} | {neither} | {pf(p)} |")
        out.append("")

    # ---------------- 2. stepwise without a binding budget ----------------
    out += ["## 2. Stepwise (steepest forward selection) without a binding budget", ""]
    full = load("syntest_stepfull", "stepwise")
    if not full:
        out += ["Not run yet.", ""]
    else:
        n_fits = [len(s) for s in full.values()]
        stopped = 0
        for p in glob.glob(str(ROOT / "syntest_stepfull" / "syn3_test_*" / "stepwise" / "rep1" / "summary.json")):
            if Path(p).parts[-4] in full:
                stopped += any("stepwise terminated" in x for x in json.loads(Path(p).read_text())["notes"])
        out += [f"Budget 1000 fits, never reached. Fits used when the method stops: minimum {min(n_fits)}, median {st.median(n_fits):.0f}, "
                f"mean {st.mean(n_fits):.1f}, maximum {max(n_fits)}; {stopped} of {len(full)} runs stopped because no addition improved the model"
                + ("." if stopped == len(full) else f" (the others reached the size limit of {fe.CONFIG['max_terms']} terms)."), ""]
        grid = sorted({7, 12, 25, 50, 75, 100, max(n_fits)} | {b for b in (150, 200) if b < max(n_fits)})
        grid = [b for b in grid if b <= max(n_fits)]
        out += HEAD + [row("Forge", b, fs[b]) for b in (7, 12)]
        for b in grid:
            out.append(row("stepwise" + (" (all runs stopped)" if b == max(n_fits) else ""), b, score(full, b)) )
        out.append("")
        curve = {b: score(full, b) for b in range(1, max(n_fits) + 1)}
        best = max(curve.values(), key=lambda s: s["exact"])
        b_best = min(b for b, s in curve.items() if s["exact"] == best["exact"])
        out.append(f"Highest exact recovery of stepwise at any number of fits: {best['exact']}/{best['n']} (first at {b_best} fits); "
                   f"when every run has stopped: {curve[max(n_fits)]['exact']}/{len(full)}.")
        for b in (7, 12):
            target = fs[b]["exact"]
            first = next((k for k in sorted(curve) if curve[k]["exact"] >= target), None)
            out.append(f"- Forge with {b} fits recovers {target}/{fs[b]['n']} exactly. Stepwise first reaches that count at "
                       + (f"**{first} fits**." if first else f"**no number of fits** (it stops at {curve[max(n_fits)]['exact']}/{len(full)})."))
            rt = fs[b]["rec"]
            first = next((k for k in sorted(curve) if curve[k]["rec"] >= rt - 1e-9), None)
            out.append(f"- Forge with {b} fits has recall {rt:.3f}. Stepwise first reaches that recall at "
                       + (f"{first} fits (precision there {curve[first]['prec']:.2f})." if first else f"no number of fits (final recall {curve[max(n_fits)]['rec']:.3f}, precision {curve[max(n_fits)]['prec']:.2f})."))
        out.append("")
        n, both, a, c, neither, p = mcnemar(forge, 12, full, max(n_fits))
        out += [f"Forge with 12 fits against stepwise run to its end, same {n} networks: both exact {both}, only Forge {a}, only stepwise {c}, "
                f"neither {neither} (exact McNemar p = {pf(p)}; not pre-specified).", ""]
        # by generating model
        by = {}
        for net in full:
            key = (TRUTH[net]["setting"], len(truth_set(net)))
            d = by.setdefault(key, [0, 0, 0])
            d[0] += 1; d[1] += exact(net, forge[net], 12) if net in forge else 0; d[2] += exact(net, full[net], max(n_fits))
        out += ["| generating model | true terms | Forge, 12 fits | stepwise, run to its end |", "|---|---|---|---|"]
        for (setting, k), (n, f, s) in sorted(by.items(), key=lambda kv: (kv[0][1], kv[0][0])):
            out.append(f"| {setting} | {k} | {f}/{n} | {s}/{n} |")
        out.append("")

    # ---------------- 3. LLM start + random edits ----------------
    out += ["## 3. Ablation: LLM Stage I + random edits (`llm_rand`)", ""]
    lr = load("syntest", "llm_rand")
    if not lr:
        out += ["Not run yet.", ""]
    else:
        rr = load("syntest", "rand_rand")
        out += ["Same Stage I prompt as Forge; Stage III replaced by uniformly random single edits with the same acceptance rule.", ""] + HEAD
        out.append(row(NAMES["forge3:stage1"], 1, score(forge, "stage1")))
        out.append(row("LLM start + random edits, first Stage I candidate", 1, score(lr, "stage1")))
        for name, runs in (("Forge (LLM start + LLM edits)", forge), (NAMES["llm_rand"], lr), (NAMES["rand_rand"] + " (random start + random edits)", rr)):
            for b in (3, 7, 12):
                out.append(row(name, b, score(runs, b)))
        out += ["", "Exact recovery on the same networks (exact McNemar test; not pre-specified):", "",
                "| comparison | fits | networks | both exact | only the first | only the second | neither | p |", "|---|---|---|---|---|---|---|---|"]
        for name, x, y in (("Forge vs LLM start + random edits (what Stage III adds)", forge, lr),
                           ("LLM start + random edits vs random local search (what Stage I adds)", lr, rr)):
            for b in (7, 12):
                n, both, a, c, neither, p = mcnemar(x, b, y, b)
                out.append(f"| {name} | {b} | {n} | {both} | {a} | {c} | {neither} | {pf(p)} |")
        same = sum(bool(forge.get(net)) and forge[net][0]["spec_hash"] == s[0]["spec_hash"] for net, s in lr.items())
        cost = [json.loads(Path(p).read_text()).get("llm_cost_usd", 0) for p in glob.glob(str(ROOT / "syntest" / "syn3_test_*" / "llm_rand" / "rep1" / "summary.json"))
                if Path(p).parts[-4] in lr]
        out += ["", f"The first Stage I candidate of the `llm_rand` run is the same specification as in the Forge run on {same} of {len(lr)} networks "
                f"(same prompt, separate call). LLM cost of the {len(cost)} runs: {sum(cost):.2f} USD.", ""]
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "recovery_syntest_budget.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
