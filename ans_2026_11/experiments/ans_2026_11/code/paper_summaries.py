#!/usr/bin/env python3
"""Three summaries for the paper, from existing records only (post hoc; rules in
analysis/paper_summaries_spec_2026-11-17.md, section B).

  python3 code/paper_summaries.py
    -> analysis/rms_q95_summary.md        RMS and Q95 of the reported models under S_eval-L
    -> analysis/stage3_acceptance.md      how often a Stage III edit is accepted, and what an accepted edit changes
    -> analysis/recovery_syntest_all100.md  recovery.py on all 100 synthetic test networks (120 nodes)

Nothing is refitted and no LLM is called.
"""
import ast, collections, csv, glob, json, os, statistics as st, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
import report as R

A = fe.EXP / "analysis"
ABL = "llm_rand"


# ------------------------------------------------------------------ RMS and Q95
def rms_q95():
    rep = R.Report("long")
    out = ["# RMS and Q95 of the reported models under S_eval-L", "",
           "Post hoc summary of quantities PROTOCOL section 8 asks for (rules: `paper_summaries_spec_2026-11-17.md`, section B). "
           "RMS = root mean square of the standardized GOF residuals z over all bins; Q95 = 95th percentile of |z| (definitions in "
           "`forge_eval.py`); max|z| is the quantity used everywhere else. Reported model of each run (6c order), usable models only "
           "(usable under both seed blocks); each value is the larger of the two seed blocks. Cell: median RMS / median Q95 / median max|z| "
           "(usable reported models of 5; of 3 on the large networks).", ""]

    def values(net, steps, b):
        m = reported(steps, b)
        if m is None:
            return None
        pair = rep.long.get((net, m["spec_hash"]), {})
        r1, r2 = pair.get("s1"), pair.get("s2")
        if not r1 or not r2 or not (r1.get("eligible") and r2.get("eligible")):
            return None
        return max(r1["rms"], r2["rms"]), max(r1["q95"], r2["q95"]), max(r1["q"], r2["q"])

    for label, nets, cols, budgets in (("Test networks", R.TEST, [R.FORGE] + R.BASELINES + [ABL], (7, 12)),
                                       ("Development networks (shown apart)", R.DEV, [R.FORGE] + R.BASELINES + [ABL], (7, 12)),
                                       ("Large networks", R.LARGE, [R.FORGE, "random", "tpe"], (7,))):
        for b in budgets:
            out += [f"## {label}, {b} fits", "", "| network | " + " | ".join(R.NAMES[m] for m in cols) + " |", "|---|" + "---|" * len(cols)]
            med = {m: {} for m in cols}
            for net in nets:
                cells = []
                for m in cols:
                    runs = R.load_runs(net, m)
                    if not runs:
                        cells.append("not run"); continue
                    vals = [v for v in (values(net, s, b) for s in runs) if v]
                    if not vals:
                        cells.append(f"– (0/{len(runs)})"); continue
                    med[m][net] = tuple(st.median(x[i] for x in vals) for i in range(3))
                    cells.append(f"{med[m][net][0]:.2f} / {med[m][net][1]:.2f} / {med[m][net][2]:.2f} ({len(vals)}/{len(runs)})")
                out.append(f"| {net} | " + " | ".join(cells) + " |")
            out.append("")
            others = [m for m in cols if m != R.FORGE]
            out += ["Networks on which Forge's median is lower / equal / higher than the other method's (networks where both have a usable reported model):", "",
                    "| quantity | " + " | ".join(R.NAMES[m] for m in others) + " |", "|---|" + "---|" * len(others)]
            for i, name in enumerate(("RMS", "Q95", "max\\|z\\|")):
                row = []
                for m in others:
                    common = [n for n in nets if n in med[R.FORGE] and n in med[m]]
                    d = [med[R.FORGE][n][i] - med[m][n][i] for n in common]
                    row.append(f"{sum(x < 0 for x in d)} / {sum(x == 0 for x in d)} / {sum(x > 0 for x in d)} of {len(common)}")
                out.append(f"| {name} | " + " | ".join(row) + " |")
            out.append("")
    (A / "rms_q95_summary.md").write_text("\n".join(out) + "\n")
    return out


# ------------------------------------------------------------------ Stage III acceptance
def edit_type(step):
    e = step.get("edit")
    if isinstance(e, str):
        try:
            e = ast.literal_eval(e)
        except Exception:
            e = None
    return (e or {}).get("edit_type") if isinstance(e, dict) else None


def edit_type_from_terms(prev_terms, terms):
    a, b = set(prev_terms), set(terms)
    add, rem = len(b - a), len(a - b)
    return {(1, 0): "add", (0, 1): "remove", (1, 1): "replace"}.get((add, rem), "other")


def acceptance(groups, origin):
    """groups: list of (label, list of trajectories).  origin: 'llm_edit' or 'random_edit'."""
    rows = []
    for label, runs in groups:
        c = collections.Counter(); dbic, dq = [], []
        for steps in runs:
            by_hash = {}
            for i, s in enumerate(steps):
                by_hash.setdefault(s["spec_hash"], s)
                if s.get("origin") != origin:
                    continue
                c["fits"] += 1
                prev_best = steps[i - 1].get("best_hash") if i else None
                prev = by_hash.get(prev_best) if prev_best else None
                kind = edit_type(s) or (edit_type_from_terms(prev["terms"], s["terms"]) if prev else "other")
                c["fit_" + str(kind)] += 1
                c["usable"] += bool(s.get("eligible"))
                if s.get("best_hash") == s["spec_hash"] and prev_best != s["spec_hash"]:
                    c["acc"] += 1
                    c["acc_" + str(kind)] += 1
                    if prev is None or not prev.get("eligible"):
                        c["from_none"] += 1
                    elif s.get("adequate") and not prev.get("adequate"):
                        c["to_adequate"] += 1
                    elif s.get("adequate") and prev.get("adequate") and s.get("bic") is not None and prev.get("bic") is not None:
                        dbic.append(s["bic"] - prev["bic"])
                    elif not s.get("adequate") and not prev.get("adequate") and s.get("q") is not None and prev.get("q") is not None:
                        dq.append(s["q"] - prev["q"])
                    else:
                        c["other_change"] += 1
        f = c["fits"]
        pct = lambda a, b: f"{a}/{b} ({100 * a / b:.0f}%)" if b else "0/0"
        rows.append(f"| {label} | {len(runs)} | {f} | {pct(c['usable'], f)} | {pct(c['acc'], f)} | "
                    + " | ".join(pct(c['acc_' + k], c['fit_' + k]) for k in ("add", "remove", "replace")) + " | "
                    f"{c['to_adequate']} | {len(dbic)}" + (f" ({st.median(dbic):.1f})" if dbic else "") + f" | {len(dq)}"
                    + (f" ({st.median(dq):.2f})" if dq else "") + f" | {c['from_none'] + c['other_change']} |")
    return rows


def syn_runs(method, truth_file, cond, max_rep=6):
    truth = {r["network"]: r for r in csv.DictReader(open(fe.EXP / truth_file))}
    out = []
    for net, r in sorted(truth.items()):
        if r["condition"] != cond or int(r["replicate"]) > max_rep:
            continue
        for p in sorted(glob.glob(str(fe.EXP / "carc_results" / "syntest" / net / method / "rep*" / "trajectory.jsonl"))):
            if os.path.exists(p.replace("trajectory.jsonl", "summary.json")):
                out.append([json.loads(l) for l in open(p)])
    return out


def stage3():
    real = lambda nets, m: [s for n in nets for s in R.load_runs(n, m)]
    head = ["| runs | number of runs | edits fitted | usable | accepted | add: accepted / fitted | remove | replace | accepted: not adequate → adequate | "
            "accepted, adequate at both ends (median BIC change) | accepted, not adequate at both ends (median change in max\\|z\\|) | accepted, other |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    T120, T500 = "data/synthetic3_truth_test_n120.csv", "data/synthetic3_truth_test_n500.csv"
    out = ["# Stage III: how often an edit is accepted, and what an accepted edit changes", "",
           "Post hoc (rules: `paper_summaries_spec_2026-11-17.md`, section B). Search-time records (acceptance is decided during search). "
           "An edit is accepted when the fitted model becomes the run's current best model under the 6c order (strictly better than the "
           "previous best). \"Other\" = the run had no usable model before the edit, or one side lacks a BIC. Edit type: as proposed by the "
           "LLM; for random edits, from the difference to the previous best model.", "",
           "## Forge (edits proposed by the LLM)", ""] + head
    out += acceptance([("test networks (10)", real(R.TEST, R.FORGE)), ("development networks (4)", real(R.DEV, R.FORGE)),
                       ("large networks (5)", real(R.LARGE, R.FORGE)),
                       ("synthetic 120 nodes, neutral description", syn_runs(R.FORGE, T120, "neu")),
                       ("synthetic 120 nodes, consistent description", syn_runs(R.FORGE, T120, "con")),
                       ("synthetic 120 nodes, misleading description", syn_runs(R.FORGE, T120, "mis")),
                       ("synthetic 500 nodes, neutral description", syn_runs(R.FORGE, T500, "neu", 10))], "llm_edit")
    out += ["", "## Random single edits under the same acceptance rule, first 12 fits of each run (for comparison)", ""] + head
    cut = lambda runs: [s[:12] for s in runs]
    out += acceptance([("LLM start + random edits, test networks", cut(real(R.TEST, ABL))),
                       ("random local search, test networks", cut(real(R.TEST, "rand_rand"))),
                       ("hill-climb from null, test networks", cut(real(R.TEST, "hill_null"))),
                       ("LLM start + random edits, synthetic 120 nodes, neutral", cut(syn_runs(ABL, T120, "neu"))),
                       ("random local search, synthetic 120 nodes, neutral", cut(syn_runs("rand_rand", T120, "neu"))),
                       ("hill-climb from null, synthetic 120 nodes, neutral", cut(syn_runs("hill_null", T120, "neu")))], "random_edit")
    out += ["", "## Forge on the test networks, by network", ""] + head
    out += acceptance([(n, R.load_runs(n, R.FORGE)) for n in R.TEST], "llm_edit")
    (A / "stage3_acceptance.md").write_text("\n".join(out) + "\n")
    return out


# ------------------------------------------------------------------ baselines on all 100 synthetic networks
def all100():
    cmd = [sys.executable, str(Path(__file__).with_name("recovery.py")), "--root", "carc_results", "--tag", "syntest",
           "--prefix", "syn3_test_", "--truth", "data/synthetic3_truth_test_n120.csv", "--budgets", "7,12", "--by", "condition"]
    table = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    out = ["# Synthetic test set, 120 nodes: all 100 networks (replicates 01-10), search-time reported model", "",
           "PROTOCOL 7a: the baselines were run on all 100 networks (neutral description); the LLM methods only on replicates 01-06, so the "
           "`forge3` and `llm_rand` rows below still have 60 runs and are the same as in `recovery_syntest.md` and "
           "`recovery_syntest_budget.md`. Produced by `code/recovery.py` with the arguments of `recovery_syntest.md` and no "
           "`--max-replicate` (called from `code/paper_summaries.py`).", "", "```", table.rstrip(), "```", ""]
    (A / "recovery_syntest_all100.md").write_text("\n".join(out) + "\n")
    return out


if __name__ == "__main__":
    for part in (rms_q95(), stage3(), all100()):
        print("\n".join(part)); print()
