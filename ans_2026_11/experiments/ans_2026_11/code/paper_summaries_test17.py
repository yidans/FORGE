#!/usr/bin/env python3
"""Summaries for the manuscript over all 17 test networks (existing records only; no fit, no LLM call).

  python3 code/paper_summaries_test17.py      -> analysis/test17_summary.md

Written 2026-11-18 for the paper draft, after analysis/report_batch2.md existed and had been read (its tables for
the 17 networks: adequate counts, mean ranks, Wilcoxon and Holm p-values, median best-q).  The 17 networks are the
ten of report.TEST plus the seven of data/batch2_networks.json (added 2026-11-17, PROTOCOL change log).  Nothing is
redefined: every quantity below is one that an existing script already computes for the ten networks, applied to
the list of 17:
  1  adequate / usable reported models per method (Report.view, as in the main table);
  2  median BIC of the adequate reported models on the networks where every Forge run is adequate;
  3  BIC penalty x GOF threshold (sensitivity.py, class Sens);
  4  density tolerance 15% (sensitivity_density_nsim.py, make);
  5  verdict from each single set of 100 simulations (sensitivity_density_nsim.py, section 2);
  6  Forge: LLM calls, waiting time and cost per run (budget_evidence.py, section 3).
The script asserts that the main setting reproduces the tables of report_batch2.md for the 17 networks.
Not computable for the seven added networks from the stored records, and therefore not here: reported models at
numbers of fits other than 7 and 12 (S_eval-L was run for those two only), the variant with random revisions
(not run), reference models, relabelled inputs, the second language model.
"""
import glob, json, math, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
import report as R
import sensitivity as S
import sensitivity_density_nsim as D

ADDED = json.loads((fe.EXP / "data" / "batch2_networks.json").read_text())["networks"]
NETS = R.TEST + ADDED
METHODS = [R.FORGE] + R.BASELINES
BUDGETS = (7, 12)
out = []
say = out.append


def dyads_of(net):
    b = json.loads((fe.EXP / "data" / "contexts" / f"{net}.json").read_text())["basic"]
    n = b["nodes"]
    return n, b["edges"], n * (n - 1) if b["directed"] else n * (n - 1) // 2


def check_dyads(long):
    """log(dyads) computed from the node count must equal (BIC + 2 loglik) / k in the stored records (usable models, finite coefficients)."""
    for net in ADDED:
        n, e, d = dyads_of(net)
        S.NET[net] = (n, e, d)
        ok = 0
        for (nn, _), pair in long.items():
            r = pair.get("s1")
            if nn != net or not r or not r.get("eligible") or r.get("bic") is None or r.get("loglik") is None or not r.get("n_parameters"):
                continue
            co = r.get("coefficients") or {}
            if len(co) != r["n_parameters"] or any(v is None or not math.isfinite(v) for v in co.values()):
                continue
            assert abs((r["bic"] + 2 * r["loglik"]) / r["n_parameters"] - math.log(d)) < 1e-6, (net, r["spec_hash"])
            ok += 1
        assert ok > 0, net


def counts(rep, b):
    per = {}
    for net in NETS:
        for m in METHODS:
            vs = [rep.view(net, reported(s, b)) for s in R.load_runs(net, m)]
            per[(net, m)] = (sum(bool(v and v["eligible"] and v["adequate"]) for v in vs), sum(bool(v and v["eligible"]) for v in vs), len(vs))
    return per


def rank_row(rep, b, scored_only):
    rk = []
    for net in NETS:
        ranks, any_adq = rep.ranks(net, b, METHODS)
        if any_adq or not scored_only:
            rk.append((net, ranks))
    cells, ps = [], []
    for m in R.BASELINES:
        d = [r[m] - r[R.FORGE] for _, r in rk]
        cells.append(f"{st.mean(r[m] for _, r in rk):.2f} ({sum(x > 0 for x in d)}/{len(d)})")
        ps.append(D.wilcoxon_exact(d))
    hs = R.holm(ps)
    return rk, st.mean(r[R.FORGE] for _, r in rk), cells, ps, hs


def main():
    base = R.Report("long")
    check_dyads(base.long)
    say("# Summaries over the 17 test networks (S_eval-L records; existing runs only)")
    say("")
    say("Script: `code/paper_summaries_test17.py` (2026-11-18). The 17 networks are the ten test networks of `report_main.md` and the seven "
        "added on 2026-11-17 (PROTOCOL change log; `report_batch2.md` reports the two sets separately and together). Written after "
        "`report_batch2.md` had been read. Each section applies an existing computation to the list of 17 networks; the main setting is "
        "asserted to reproduce `report_batch2.md`. Wilcoxon p-values: exact null distribution without a tie correction, as in the "
        "existing reports.")
    say("")
    assert not base.missing_keys

    # ---- 1. adequate reported models
    say("## 1. Reported models that are adequate (and usable), by method")
    say("")
    tot = {}
    for b in BUDGETS:
        per = counts(base, b)
        say(f"### {b} fits")
        say("")
        say("Cell: adequate / usable / runs.")
        say("")
        say("| network | " + " | ".join(R.NAMES[m] for m in METHODS) + " | some method adequate |")
        say("|---|" + "---|" * (len(METHODS) + 1))
        none = []
        for net in NETS:
            hit = any(per[(net, m)][0] for m in METHODS)
            if not hit:
                none.append(net)
            say(f"| {net} | " + " | ".join("/".join(str(x) for x in per[(net, m)]) for m in METHODS) + f" | {'yes' if hit else 'no'} |")
        tot[b] = {m: tuple(sum(per[(net, m)][i] for net in NETS) for i in range(3)) for m in METHODS}
        say("| **all 17** | " + " | ".join("**" + "/".join(str(x) for x in tot[b][m]) + "**" for m in METHODS) + " | |")
        say("")
        say(f"Networks on which no method reports an adequate model after {b} fits ({len(none)}): {', '.join(none)}.")
        full = [net for net in NETS if per[(net, R.FORGE)][0] == per[(net, R.FORGE)][2]]
        only = [net for net in NETS if per[(net, R.FORGE)][0] > 0 and not any(per[(net, m)][0] for m in R.BASELINES)]
        zero = [net for net in NETS if per[(net, R.FORGE)][0] == 0 and any(per[(net, m)][0] for m in R.BASELINES)]
        say(f"Networks on which every Forge run is adequate ({len(full)}): {', '.join(full)}.")
        say(f"Networks on which Forge reports an adequate model and no other method does ({len(only)}): {', '.join(only)}.")
        say(f"Networks on which another method reports an adequate model and Forge does not ({len(zero)}): {', '.join(zero)}.")
        say("")
    assert [tot[12][m][0] for m in METHODS] == [39, 13, 10, 21, 24, 25], tot[12]

    # ---- 1b. main table and all-network scoring, reproduced
    say("### Mean rank under the adequacy-then-BIC order (reproduces `report_batch2.md`, 17 networks)")
    say("")
    say("Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank.")
    say("")
    say("| b | networks | scored | Forge | " + " | ".join(R.NAMES[m] for m in R.BASELINES) + " | Wilcoxon p, min–max | Holm p, min–max |")
    say("|---|---|---|---|" + "---|" * len(R.BASELINES) + "---|---|")
    main_rows = {}
    for b in BUDGETS:
        for scored_only in (True, False):
            rk, f, cells, ps, hs = rank_row(base, b, scored_only)
            main_rows[(b, scored_only)] = (len(rk), f, hs)
            say(f"| {b} | {'some method adequate' if scored_only else 'all 17'} | {len(rk)} | {f:.2f} | " + " | ".join(cells)
                + f" | {min(ps):.3f}–{max(ps):.3f} | {min(hs):.3f}–{max(hs):.3f} |")
    say("")
    n, f, hs = main_rows[(12, True)]
    assert n == 12 and f"{f:.2f}" == "5.53" and all(f"{h:.3f}" == "0.002" for h in hs), main_rows[(12, True)]
    n, f, hs = main_rows[(7, True)]
    assert n == 8 and f"{f:.2f}" == "5.78" and all(f"{h:.3f}" == "0.039" for h in hs), main_rows[(7, True)]
    n, f, hs = main_rows[(12, False)]
    assert n == 17 and f"{f:.2f}" == "7.95" and f"{min(hs):.3f}" == "0.001" and f"{max(hs):.3f}" == "0.005", main_rows[(12, False)]

    # ---- 2. median BIC where every Forge run is adequate
    say("## 2. Median BIC of the adequate reported models, networks where every Forge run is adequate (12 fits)")
    say("")
    say("Cell: median BIC of the method's adequate reported models with a BIC (number of such models); – when it has none.")
    say("")
    say("| network | " + " | ".join(R.NAMES[m] for m in METHODS) + " | Forge lowest |")
    say("|---|" + "---|" * (len(METHODS) + 1))
    low = 0
    rows2 = 0
    for net in NETS:
        med = {}
        for m in METHODS:
            vs = [base.view(net, reported(s, 12)) for s in R.load_runs(net, m)]
            bic = [v["bic"] for v in vs if v and v["eligible"] and v["adequate"] and v["bic"] is not None]
            med[m] = (st.median(bic), len(bic)) if bic else None
        runs = len(R.load_runs(net, R.FORGE))
        if not med[R.FORGE] or med[R.FORGE][1] != runs:
            continue
        rows2 += 1
        others = [med[m][0] for m in R.BASELINES if med[m]]
        lowest = all(med[R.FORGE][0] < x for x in others)
        low += lowest
        say(f"| {net} | " + " | ".join(f"{med[m][0]:.1f} ({med[m][1]})" if med[m] else "–" for m in METHODS) + f" | {'yes' if lowest else 'no'} |")
    say("")
    say(f"Forge has the lowest median BIC on {low} of these {rows2} networks.")
    say("")

    # ---- 3. BIC penalty x threshold
    for b in BUDGETS:
        for net in NETS:
            a, _ = base.ranks(net, b, METHODS)
            c, _ = S.Sens(S.PEN[0][1], 0.05).ranks(net, b, METHODS)
            assert all(abs(a[m] - c[m]) < 1e-9 for m in a), (net, b)
    say("## 3. BIC penalty and GOF threshold (final scoring only; `sensitivity.py` applied to 17 networks)")
    say("")
    say("The same reported models are re-ordered; no run reports a different model. With log(dyads) and α = 0.05 the ranks equal those of "
        "the main table on every network (asserted). Dyad counts of the seven added networks are n(n−1) or n(n−1)/2 and were checked "
        "against (BIC + 2 loglik) / k of the stored records.")
    say("")
    for title, scored_only in (("### 3a. Networks where some method reaches an adequate model", True), ("### 3b. All 17 networks", False)):
        say(title)
        say("")
        say("| b | penalty | α | networks | Forge | " + " | ".join(R.NAMES[m] for m in R.BASELINES) + " | Wilcoxon p, min–max | Holm p, min–max | Forge best mean rank |")
        say("|---|---|---|---|---|" + "---|" * len(R.BASELINES) + "---|---|---|")
        for b in BUDGETS:
            for pname, pen in S.PEN:
                for alpha in S.ALPHA:
                    rk, f, cells, ps, hs = rank_row(S.Sens(pen, alpha), b, scored_only)
                    best = all(f < st.mean(r[m] for _, r in rk) for m in R.BASELINES)
                    say(f"| {b} | {pname} | {alpha:.2f} | {len(rk)} | {f:.2f} | " + " | ".join(cells)
                        + f" | {min(ps):.3f}–{max(ps):.3f} | {min(hs):.3f}–{max(hs):.3f} | {'yes' if best else 'no'} |")
        say("")
    say("### 3c. Adequate reported models by threshold (of 85 runs per method; the penalty does not enter)")
    say("")
    say("| b | α | " + " | ".join(R.NAMES[m] for m in METHODS) + " | scored networks |")
    say("|---|---|" + "---|" * (len(METHODS) + 1))
    for b in BUDGETS:
        for alpha in S.ALPHA:
            per = counts(S.Sens(S.PEN[0][1], alpha), b)
            scored = sum(any(per[(net, m)][0] for m in METHODS) for net in NETS)
            say(f"| {b} | {alpha:.2f} | " + " | ".join(str(sum(per[(net, m)][0] for net in NETS)) for m in METHODS) + f" | {scored} |")
    say("")

    # ---- 4. density tolerance
    say("## 4. Density tolerance 15% (final scoring only; `sensitivity_density_nsim.py` applied to 17 networks)")
    say("")
    say("| b | density tolerance | networks | scored | Forge | " + " | ".join(R.NAMES[m] for m in R.BASELINES) + " | Wilcoxon p, min–max | Holm p, min–max | adequate runs: " + ", ".join(R.NAMES[m] for m in METHODS) + " |")
    say("|---|---|---|---|---|" + "---|" * len(R.BASELINES) + "---|---|---|")
    for b in BUDGETS:
        for tol, name in ((0.15, "15%"), (D.MAIN_TOL, f"{100 * D.MAIN_TOL:.0f}% [main]")):
            rep = D.make(tol)
            per = counts(rep, b)
            adq = ", ".join(str(sum(per[(net, m)][0] for net in NETS)) for m in METHODS)
            for scored_only in (True, False):
                rk, f, cells, ps, hs = rank_row(rep, b, scored_only)
                say(f"| {b} | {name} | {'some method adequate' if scored_only else 'all 17'} | {len(rk)} | {f:.2f} | " + " | ".join(cells)
                    + f" | {min(ps):.3f}–{max(ps):.3f} | {min(hs):.3f}–{max(hs):.3f} | {adq} |")
    say("")

    # ---- 5. single simulation sets
    say("## 5. Adequate reported models if one set of 100 simulations decided (of 85 runs)")
    say("")
    say("Each of the ten sets in turn (five per seed block); the model must still be usable under both blocks. As in "
        "`sensitivity_density_nsim.md`, section 2b; a verdict from 50 or 200 simulations cannot be recomputed from the stored records.")
    say("")
    say("| b | method | main rule | single set: minimum | median | maximum | usable reported models | sets disagree |")
    say("|---|---|---|---|---|---|---|---|")
    alpha = float(fe.CONFIG["metric"]["adequacy_alpha"])
    for b in BUDGETS:
        for m in METHODS:
            cnt, n_us, mix, main_adq = [0] * 10, 0, 0, 0
            for net in NETS:
                for s in R.load_runs(net, m):
                    mod = reported(s, b)
                    v = base.view(net, mod)
                    if not (v and v["eligible"]):
                        continue
                    main_adq += bool(v["adequate"])
                    pair = base.long[(net, mod["spec_hash"])]
                    ps = list(pair["s1"].get("gof_p_values") or []) + list(pair["s2"].get("gof_p_values") or [])
                    if len(ps) != 10:
                        continue
                    n_us += 1
                    verdicts = [p >= alpha for p in ps]
                    for i, x in enumerate(verdicts):
                        cnt[i] += x
                    mix += (any(verdicts) and not all(verdicts))
            say(f"| {b} | {R.NAMES[m]} | {main_adq} | {min(cnt)} | {st.median(cnt):.0f} | {max(cnt)} | {n_us} | {mix} |")
    say("")

    # ---- 6. cost and time of Forge runs
    say("## 6. Forge: LLM calls, waiting time and cost per run (as `budget_evidence.md`, section 3)")
    say("")
    say("| networks | runs | fits | LLM calls | LLM seconds | LLM cost (USD) | fit seconds | total seconds | LLM share of time |")
    say("|---|---|---|---|---|---|---|---|---|")
    rows = {}
    for group, nets in (("17 test networks", NETS), ("ten networks of report_main.md", R.TEST), ("seven added networks", ADDED),
                        ("4 development networks", R.DEV), ("5 large networks", R.LARGE)):
        rr = []
        for net in nets:
            for root in R.roots(net):
                for p in sorted(glob.glob(str(root / net / R.FORGE / "rep*" / "trajectory.jsonl"))):
                    d = Path(p).parent
                    if not (d / "summary.json").exists():
                        continue
                    steps = [json.loads(l) for l in open(p)]
                    calls = [json.load(open(q)) for q in sorted(glob.glob(str(d / "llm_calls" / "*.json")))]
                    rr.append({"fits": len(steps), "calls": len(calls), "llm_s": sum(c.get("seconds") or 0 for c in calls),
                               "cost": sum((c.get("usage") or {}).get("cost_usd") or 0 for c in calls),
                               "fit_s": sum(x.get("eval_seconds") or 0 for x in steps)})
        rows[group] = rr
        m = {k: st.mean(r[k] for r in rr) for k in rr[0]}
        total = m["llm_s"] + m["fit_s"]
        say(f"| **{group}, mean per run** | {len(rr)} | {m['fits']:.1f} | {m['calls']:.1f} | {m['llm_s']:.0f} | {m['cost']:.3f} | "
            f"{m['fit_s']:.0f} | {total:.0f} | {100 * m['llm_s'] / total:.0f}% |")
    allr = rows["17 test networks"] + rows["4 development networks"] + rows["5 large networks"]
    t10 = rows["ten networks of report_main.md"]
    assert len(t10) == 50 and f"{st.mean(r['cost'] for r in t10):.3f}" == "0.125" and f"{st.mean(r['calls'] for r in t10):.1f}" == "10.2"
    say("")
    say(f"All {len(allr)} Forge runs on real networks (17 test, 4 development, 5 large): LLM cost {sum(r['cost'] for r in allr):.2f} USD in total, "
        f"median {st.median(r['cost'] for r in allr):.3f}, maximum {max(r['cost'] for r in allr):.3f} USD per run; "
        f"{st.mean(r['calls'] for r in allr):.1f} LLM calls per run on average. The {len(rows['17 test networks'])} runs on the test networks cost "
        f"{sum(r['cost'] for r in rows['17 test networks']):.2f} USD.")
    say("")
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "test17_summary.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
