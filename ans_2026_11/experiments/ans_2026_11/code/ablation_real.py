#!/usr/bin/env python3
"""Forge against "LLM start + random edits" (llm_rand) on the real networks, under S_eval-L.

  python3 code/ablation_real.py          -> analysis/ablation_llm_rand_real.md

Post hoc (rules: analysis/paper_summaries_spec_2026-11-17.md, section A).  Reads the existing search
trajectories and S_eval-L records only; nothing is refitted and no LLM is called.  Same definitions as the
main table (report.py): usable / adequate under both seed blocks, max|z| and BIC the worse of the two,
reported model by analyze.reported, order of PROTOCOL 2/6c.
"""
import glob, json, os, re, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
import report as R

ABL = "llm_rand"
SEVEN = [R.FORGE, ABL] + R.BASELINES
BUDGETS = (7, 12)


def wilcoxon_exact(diffs):
    """Two-sided Wilcoxon signed-rank p from the exact null distribution without a tie correction.  This reproduces
    the p-values already in report_main.md, posthoc_checks.md and sensitivity.md.  The default of SciPy 1.15 treats
    tied |differences| differently (for example 0.051 instead of 0.064 for TPE, 12 fits, ten networks)."""
    from scipy.stats import wilcoxon as w
    nz = [d for d in diffs if d != 0]
    if len(nz) < 1:
        return 1.0
    try:
        try:
            return float(w(nz, alternative="two-sided", method="exact").pvalue)
        except TypeError:
            return float(w(nz, alternative="two-sided", mode="exact").pvalue)
    except ValueError:
        return 1.0


def runs_by_rep(net, method):
    out = {}
    for root in R.roots(net):
        for p in glob.glob(str(root / net / method / "rep*" / "trajectory.jsonl")):
            if os.path.exists(p.replace("trajectory.jsonl", "summary.json")):
                out[int(re.search(r"rep(\d+)", p).group(1))] = [json.loads(l) for l in open(p)]
    return out


def cell(views):
    us = [v for v in views if v and v["eligible"]]
    ad = [v for v in us if v["adequate"]]
    bic = [v["bic"] for v in ad if v["bic"] is not None]
    return len(us), len(ad), (st.median(bic) if bic else None)


def main():
    rep = R.Report("long")
    out = ["# Forge against LLM start + random edits on the real networks (S_eval-L)", "",
           "Post hoc (rules written before the run: `analysis/paper_summaries_spec_2026-11-17.md`, section A). Existing records only. "
           "`llm_rand` uses the same Stage I prompt as Forge and replaces Stage III by uniformly random single edits under the same "
           "acceptance rule. Five repetitions per method and network. Development networks are shown apart; `llm_rand` was not run on "
           "florentine and kapferer. Median BIC is over the adequate reported models that have a BIC; \"–\" with a non-zero adequate count means "
           "an adequate model without a BIC (a coefficient fixed at minus infinity, see posthoc_checks.md section 2).", "",
           "Wilcoxon p-values: exact null distribution without a tie correction, which reproduces the values in `report_main.md`, `posthoc_checks.md` and `sensitivity.md`; the default of SciPy 1.15 handles tied differences differently and gives, for example, 0.051 instead of 0.064 for TPE at 12 fits on ten networks.", ""]
    for label, nets in (("Test networks (10)", R.TEST), ("Development networks with llm_rand runs", R.DEV)):
        nets = [n for n in nets if runs_by_rep(n, ABL)]
        out += [f"## {label}", ""]
        for b in BUDGETS:
            out += [f"### {b} fits", "",
                    "| network | Forge: usable | adequate | median BIC | LLM start + random edits: usable | adequate | median BIC | mean rank Forge | mean rank LLM start + random edits | pairs with both adequate | BIC difference, median (Forge − other) | Forge lower / equal / higher | same first Stage I candidate |",
                    "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
            tot = {"fu": 0, "fa": 0, "lu": 0, "la": 0, "n": 0, "pairs": 0, "lo": 0, "eq": 0, "hi": 0, "same": 0, "np": 0}
            rk_f, rk_l, scored, diffs_all = [], [], [], []
            for net in nets:
                F, L = runs_by_rep(net, R.FORGE), runs_by_rep(net, ABL)
                vf = {k: rep.view(net, reported(s, b)) for k, s in F.items()}
                vl = {k: rep.view(net, reported(s, b)) for k, s in L.items()}
                fu, fa, fb = cell(vf.values()); lu, la, lb = cell(vl.values())
                ranks, any_adq = rep.ranks(net, b, SEVEN)
                rk_f.append(ranks[R.FORGE]); rk_l.append(ranks[ABL]); scored.append(any_adq)
                d = []
                for k in sorted(set(F) & set(L)):
                    a, c = vf[k], vl[k]
                    if a and c and a["eligible"] and c["eligible"] and a["adequate"] and c["adequate"] and a["bic"] is not None and c["bic"] is not None:
                        d.append(a["bic"] - c["bic"])
                same = sum(F[k][0]["spec_hash"] == L[k][0]["spec_hash"] for k in set(F) & set(L)
                           if F[k][0].get("origin") == "llm_candidate1" and L[k][0].get("origin") == "llm_candidate1")
                npair = len(set(F) & set(L))
                lo, eq, hi = sum(x < 0 for x in d), sum(x == 0 for x in d), sum(x > 0 for x in d)
                for key, val in (("fu", fu), ("fa", fa), ("lu", lu), ("la", la), ("n", len(F)), ("pairs", len(d)), ("lo", lo), ("eq", eq),
                                 ("hi", hi), ("same", same), ("np", npair)):
                    tot[key] += val
                diffs_all += d
                f = lambda x: "–" if x is None else f"{x:.1f}"
                out.append(f"| {net} | {fu}/{len(F)} | {fa}/{len(F)} | {f(fb)} | {lu}/{len(L)} | {la}/{len(L)} | {f(lb)} | {ranks[R.FORGE]:.1f} | "
                           f"{ranks[ABL]:.1f} | {len(d)} | {f(st.median(d)) if d else '–'} | {lo} / {eq} / {hi} | {same}/{npair} |")
            dr = [l - f for f, l in zip(rk_f, rk_l)]
            out.append(f"| **all** | **{tot['fu']}/{tot['n']}** | **{tot['fa']}/{tot['n']}** | | **{tot['lu']}/{tot['n']}** | **{tot['la']}/{tot['n']}** | | "
                       f"**{st.mean(rk_f):.1f}** | **{st.mean(rk_l):.1f}** | **{tot['pairs']}** | "
                       f"**{st.median(diffs_all):.1f}**" + f" | **{tot['lo']} / {tot['eq']} / {tot['hi']}** | **{tot['same']}/{tot['np']}** |"
                       if diffs_all else "| **all** | | | | | | | | | 0 | – | – | |")
            out.append("")
            out.append(f"Mean rank: the 35 runs of seven methods (Forge, LLM start + random edits, five baselines) ranked together per network "
                       f"under the 6c order (1 = best). Forge has the better / equal / worse mean rank than LLM start + random edits on "
                       f"{sum(x > 0 for x in dr)} / {sum(x == 0 for x in dr)} / {sum(x < 0 for x in dr)} of {len(dr)} networks"
                       + (f" (two-sided Wilcoxon p = {wilcoxon_exact(dr):.3f}); on the {sum(scored)} networks where one of the seven methods reaches an "
                          f"adequate model: {sum(x > 0 for x, s in zip(dr, scored) if s)} / {sum(x == 0 for x, s in zip(dr, scored) if s)} / "
                          f"{sum(x < 0 for x, s in zip(dr, scored) if s)} (p = {wilcoxon_exact([x for x, s in zip(dr, scored) if s]):.3f})."
                          if len(dr) > 2 else "."))
            out.append("")
    if rep.missing_keys:
        out.append(f"WARNING: {len(rep.missing_keys)} reported models have no complete S_eval-L record and were treated as missing.")
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "ablation_llm_rand_real.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
