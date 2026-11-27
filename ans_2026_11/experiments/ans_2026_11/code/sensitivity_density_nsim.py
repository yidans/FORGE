#!/usr/bin/env python3
"""Sensitivity of the final scoring to the density tolerance, and what the stored records say about
simulation noise in the adequacy verdict.

  python3 code/sensitivity_density_nsim.py     -> analysis/sensitivity_density_nsim.md

Post hoc (rules: analysis/paper_summaries_spec_2026-11-17.md, section C).  S_eval-L records only; the same
reported models are re-scored, nothing is refitted, no run reports a different model.
"""
import statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
import report as R

METHODS = [R.FORGE] + R.BASELINES
BUDGETS = (7, 12)
MAIN_TOL = float(fe.CONFIG["density"]["tolerance"])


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


def make(tol):
    class Tol(R.Report):
        """Report whose notion of 'usable' uses another density tolerance (final scoring only)."""
        def view(self, net, model):
            v = super().view(net, model)
            if v is None or not v["eligible"] or tol >= MAIN_TOL:
                return v
            pair = self.long[(net, model["spec_hash"])]
            errs = [pair[l].get("density_abs_rel_error") for l in ("s1", "s2")]
            if any(e is not None and e > tol for e in errs):
                v = dict(v, eligible=False, adequate=False, q=None, bic=None, q_sets=[])
            return v
    return Tol("long")


def row(rep, nets_all, b, scored_only):
    rk = []
    for net in nets_all:
        ranks, any_adq = rep.ranks(net, b, METHODS)
        if any_adq or not scored_only:
            rk.append(ranks)
    if not rk:
        return 0, None, [], [], []
    cells, ps = [], []
    for m in R.BASELINES:
        d = [r[m] - r[R.FORGE] for r in rk]
        cells.append(f"{st.mean(r[m] for r in rk):.2f} ({sum(x > 0 for x in d)}/{len(d)})")
        ps.append(wilcoxon_exact(d))
    return len(rk), st.mean(r[R.FORGE] for r in rk), cells, ps, R.holm(ps)


def adequate_counts(rep, nets, b):
    out = {}
    for m in METHODS:
        vs = [rep.view(n, reported(s, b)) for n in nets for s in R.load_runs(n, m)]
        out[m] = (sum(bool(v and v["eligible"] and v["adequate"]) for v in vs), sum(bool(v and v["eligible"]) for v in vs), len(vs))
    return out


def main():
    out = ["# Sensitivity to the density tolerance and to simulation noise (S_eval-L records; post hoc)", "",
           "Rules written before the run: `paper_summaries_spec_2026-11-17.md`, section C. The searches used a tolerance of 25% when "
           "accepting edits and choosing the reported model; here only the final scoring changes, so every run reports the same model as "
           "in the main table.", "",
           "Wilcoxon p-values: exact null distribution without a tie correction, which reproduces the values in `report_main.md`, `posthoc_checks.md` and `sensitivity.md`; the default of SciPy 1.15 handles tied differences differently and gives, for example, 0.051 instead of 0.064 for TPE at 12 fits on ten networks.", "",
           "## 1. Density tolerance", "",
           "15%: a model whose simulated edge count differs from the observed one by more than 15% under either seed block is unusable. "
           "35%: see section 1c; models rejected at 25% have no GOF record, so the 35% rows equal the main setting except for the models "
           "listed there.", ""]
    reps = {tol: make(tol) for tol in (0.15, MAIN_TOL)}
    # check: main setting reproduces the main table
    n7, f7, _, p7, _ = row(reps[MAIN_TOL], R.TEST, 7, True)
    n12, f12, _, p12, _ = row(reps[MAIN_TOL], R.TEST, 12, True)
    assert (n7, round(f7, 2), n12, round(f12, 2)) == (4, 4.22, 6, 4.97), (n7, f7, n12, f12)
    assert adequate_counts(reps[MAIN_TOL], R.TEST, 12)[R.FORGE][0] == 21
    for title, nets, scored_only in (("1a. Main table (PROTOCOL 8a): test networks where some method reaches an adequate model", R.TEST, True),
                                     ("1b. Same order scored on all ten test networks (post hoc supplement)", R.TEST, False),
                                     ("1d. Development networks, scored ones only (listed separately)", R.DEV, True)):
        out += [f"### {title}", "", "Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank.", "",
                "| b | density tolerance | networks | Forge | " + " | ".join(R.NAMES[m] for m in R.BASELINES) + " | Wilcoxon p, min–max | Holm p, min–max |",
                "|---|---|---|---|" + "---|" * (len(R.BASELINES) + 2)]
        for b in BUDGETS:
            for tol in (0.15, MAIN_TOL):
                n, f, cells, ps, hs = row(reps[tol], nets, b, scored_only)
                tag = f"{int(round(100 * tol))}%" + (" [main]" if tol == MAIN_TOL else "")
                out.append(f"| {b} | {tag} | {n} | {f:.2f} | " + " | ".join(cells) + f" | {min(ps):.3f}–{max(ps):.3f} | {min(hs):.3f}–{max(hs):.3f} |"
                           if n else f"| {b} | {tag} | 0 | – |" + " – |" * (len(R.BASELINES) + 2))
        out.append("")
    out += ["### Reported models that are usable and adequate, by tolerance (test networks, 50 repetitions per method)", "",
            "| b | density tolerance | " + " | ".join(f"{R.NAMES[m]}: adequate" + " | usable" for m in METHODS) + " |",
            "|---|---|" + "---|---|" * len(METHODS)]
    for b in BUDGETS:
        for tol in (0.15, MAIN_TOL):
            c = adequate_counts(reps[tol], R.TEST, b)
            out.append(f"| {b} | {int(round(100 * tol))}% | " + " | ".join(f"{c[m][0]}/{c[m][2]} | {c[m][1]}/{c[m][2]}" for m in METHODS) + " |")
    out.append("")
    # which reported models change at 15%
    rep = reps[MAIN_TOL]
    out += ["Reported models that are usable at 25% and unusable at 15% (per repetition; adequate ones in brackets):", ""]
    for b in BUDGETS:
        parts = []
        for m in METHODS:
            k = a = 0
            for n in R.TEST:
                for s in R.load_runs(n, m):
                    v0, v1 = reps[MAIN_TOL].view(n, reported(s, b)), reps[0.15].view(n, reported(s, b))
                    if v0 and v0["eligible"] and not v1["eligible"]:
                        k += 1; a += bool(v0["adequate"])
            parts.append(f"{R.NAMES[m]} {k} ({a})")
        out.append(f"- {b} fits: " + "; ".join(parts))
    out.append("")
    # ---- 1c: 35%
    out += ["### 1c. Tolerance 35%", "",
            "A model rejected by the density check at 25% was not simulated for GOF (`eval_spec.R` stops there), so it has no max|z| and no "
            "adequacy verdict. Reported models (per repetition) that are unusable only because of the density check and whose error is at "
            "most 35% under both seed blocks, i.e. that a 35% tolerance would admit but that cannot be scored:", ""]
    total = 0
    for b in BUDGETS:
        for label, nets in (("test", R.TEST), ("development", R.DEV)):
            for m in METHODS:
                for n in nets:
                    for s in R.load_runs(n, m):
                        mod = reported(s, b)
                        if mod is None:
                            continue
                        pair = rep.long.get((n, mod["spec_hash"]), {})
                        r1, r2 = pair.get("s1"), pair.get("s2")
                        if not r1 or not r2 or (r1.get("eligible") and r2.get("eligible")):
                            continue
                        sts = (r1.get("status"), r2.get("status"))
                        if all(x in ("OK", "DENSITY_REJECT") for x in sts) and "DENSITY_REJECT" in sts:
                            errs = [r.get("density_abs_rel_error") for r in (r1, r2)]
                            if all(e is not None and e <= 0.35 for e in errs):
                                total += 1
                                out.append(f"- {label}, {b} fits, {n}, {R.NAMES[m]}: `{' + '.join(mod['terms'])}` (errors {errs[0]:.3f} / {errs[1]:.3f}; status {sts[0]} / {sts[1]})")
    out += [f"Total: {total}. " + ("With none, the 35% scoring is identical to the main table." if total == 0 else
            "These stay unusable here, so for the methods and networks listed the 35% result is a lower bound; all other entries are identical to the main table."), ""]
    # ---- 2: simulation noise
    out += ["## 2. Number of simulations: what the stored records allow", "",
            "The adequacy verdict of the main table: under each seed block, five sets of 100 simulations give five Monte Carlo p-values; the "
            "block's p is their median; a model is adequate when p ≥ 0.05 under both blocks. The S_eval-L records on this computer hold the "
            "five p-values and the five max|z| values per block, not the statistics of the individual simulated networks (those are in the "
            "evaluation cache on CARC). **A verdict from 50 or from 200 simulations therefore cannot be recomputed from these records**; it "
            "could be recomputed on CARC from the cached simulations without refitting. The two tables below describe how much the verdict "
            "depends on which 100 simulations are used; they are not a substitute for that recomputation.", "",
            "### 2a. Agreement of the ten single-set verdicts (usable reported models, test networks, per repetition)", "",
            "| b | method | usable reported models | all ten sets say adequate | all ten say not adequate | sets disagree | of the disagreeing: adequate under the main rule |",
            "|---|---|---|---|---|---|---|"]
    alpha = float(fe.CONFIG["metric"]["adequacy_alpha"])
    single = {}
    for b in BUDGETS:
        for m in METHODS:
            n_us = yes = no = mix = mix_ad = 0
            counts = [0] * 10
            for n in R.TEST:
                for s in R.load_runs(n, m):
                    mod = reported(s, b)
                    v = rep.view(n, mod)
                    if not (v and v["eligible"]):
                        continue
                    pair = rep.long[(n, mod["spec_hash"])]
                    ps = list(pair["s1"].get("gof_p_values") or []) + list(pair["s2"].get("gof_p_values") or [])
                    if len(ps) != 10:
                        continue
                    n_us += 1
                    verdicts = [p >= alpha for p in ps]
                    for i, x in enumerate(verdicts):
                        counts[i] += x
                    if all(verdicts): yes += 1
                    elif not any(verdicts): no += 1
                    else:
                        mix += 1; mix_ad += bool(v["adequate"])
            single[(b, m)] = (counts, adequate_counts(rep, R.TEST, b)[m][0])
            out.append(f"| {b} | {R.NAMES[m]} | {n_us} | {yes} | {no} | {mix} | {mix_ad} |")
    out += ["", "### 2b. Adequate reported models if one set of 100 simulations decided (test networks, of 50 repetitions)", "",
            "Each of the ten sets in turn (five per seed block); the model must still be usable under both blocks.", "",
            "| b | method | main rule | single set: minimum | median | maximum |", "|---|---|---|---|---|---|"]
    for b in BUDGETS:
        for m in METHODS:
            counts, main = single[(b, m)]
            out.append(f"| {b} | {R.NAMES[m]} | {main} | {min(counts)} | {st.median(counts):.0f} | {max(counts)} |")
    out.append("")
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "sensitivity_density_nsim.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
