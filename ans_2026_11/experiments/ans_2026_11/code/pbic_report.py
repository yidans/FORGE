#!/usr/bin/env python3
"""PBIC of the reported models on the 17 test networks (PROTOCOL change log 2026-11-26, entry "补算 PBIC").

  python3 code/pbic_report.py --list OUT.json     write the list of reported models for code/pbic_reported.R
  python3 code/pbic_report.py                     read analysis/pbic_reported.jsonl, write analysis/pbic_summary.md

PBIC = BIC of the maximum pseudo-likelihood fit (code/pbic_reported.R).  The quantity is listed in PROTOCOL section 8;
it was not computed in any run (config.json: compute_pbic = false) and is computed here after all results were seen.
No model is refitted by MCMC, no run reports a different model, usability and adequacy are those of S_eval-L.
(a) median PBIC per network and method; (b) the order of the main table with PBIC in place of BIC; (c) rank
correlation of BIC and PBIC within each network.  (b) and (c) are post hoc uses.
"""
import argparse, json, math, re, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
import report as R
import sensitivity as S
import paper_summaries_test17 as T
from scipy.stats import spearmanr

NETS, METHODS, BUDGETS = T.NETS, T.METHODS, (7, 12)
STORE = fe.EXP / "analysis" / "pbic_reported.jsonl"
DYAD_INDEPENDENT = re.compile(r"^(edges|nodematch|nodefactor|nodeifactor|nodeofactor|nodecov|nodeicov|nodeocov|absdiff|nodemix|edgecov)\b")


def needed():
    need = {}
    for net in NETS:
        for m in METHODS:
            for steps in R.load_runs(net, m):
                for b in BUDGETS:
                    mod = reported(steps, b)
                    if mod is not None:
                        need[(net, mod["spec_hash"])] = mod["terms"]
    return need


class PB(S.Sens):
    """Main-table order with PBIC in place of BIC among the adequate models; everything else as in the main table."""

    def __init__(self, alpha, pbic):
        super().__init__(S.PEN[0][1], alpha)
        self.pbic = pbic

    def key(self, net, steps, b):
        model = reported(steps, b)
        v = self.view(net, model)
        if v is None or not v["eligible"]:
            return (2, 0.0)
        if v["adequate"] and v["bic"] is not None:
            p = self.pbic.get((net, model["spec_hash"]))
            return (0, float(p) if p is not None else math.inf)      # adequate without a PBIC: after those that have one
        return (1, float(v["q"]))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--list"); a = ap.parse_args()
    need = needed()
    if a.list:
        size = {net: T.dyads_of(net)[2] for net in NETS}
        models = [{"network": n, "spec_hash": h, "terms": t, "network_rds": str(fe.EXP / "data" / "networks" / f"{n}.rds")}
                  for (n, h), t in sorted(need.items(), key=lambda kv: (size[kv[0][0]], kv[0]))]
        Path(a.list).write_text(json.dumps(models))
        print(f"{len(models)} reported models")
        return

    rows = [json.loads(l) for l in STORE.open() if l.strip()]
    pbic = {(r["network"], r["spec_hash"]): r.get("pbic") for r in rows}
    assert set(need) <= set(pbic), "models without a PBIC record"
    missing = sorted(k for k in need if pbic[k] is None)
    base = R.Report("long")
    T.check_dyads(base.long)
    out = []; say = out.append
    say("# PBIC of the reported models, 17 test networks")
    say("")
    say("Script: `code/pbic_report.py` (2026-11-26); values in `analysis/pbic_reported.jsonl` (from `code/pbic_reported.R`, R 4.3.1, "
        f"ergm {rows[0]['ergm_version']}). PBIC = −2 log pseudo-likelihood at the maximum pseudo-likelihood estimate + k log(dyads), the BIC that "
        "ergm reports for a fit with `estimate = \"MPLE\"`. PROTOCOL section 8 lists PBIC among the quantities to report; no run computed it "
        "(`compute_pbic` was false), and it was computed on 2026-11-26, after all results had been seen. The models are the ones each method "
        "reported after 7 and after 12 fits; usability and adequacy are those of the main evaluation (S_eval-L). Sections 2 and 3 are post hoc uses.")
    say("")
    say(f"Reported models: {len(need)} distinct (network, specification) pairs; PBIC missing for {len(missing)}"
        + (": " + ", ".join(f"{n}/{h}" for n, h in missing) if missing else "") + ".")

    # check: for a dyad-independent model the pseudo-likelihood is the likelihood, so PBIC must equal the stored BIC
    n_di, worst = 0, 0.0
    for (net, h), terms in need.items():
        pair = base.long.get((net, h), {})
        r = pair.get("s1")
        if not r or r.get("bic") is None or pbic[(net, h)] is None or not all(DYAD_INDEPENDENT.match(t) for t in terms):
            continue
        n_di += 1
        worst = max(worst, abs(r["bic"] - pbic[(net, h)]) / max(1.0, abs(r["bic"])))
    say(f"Check: for the {n_di} reported models without a dependence term the pseudo-likelihood is the likelihood; "
        f"the largest relative difference between PBIC and the stored BIC is {worst:.1e}.")
    say("")

    # ---- (a) median PBIC
    say("## 1. Median PBIC of the usable reported models")
    say("")
    say("Cell: median PBIC (usable reported models / runs). A model is usable when it passed the convergence and density checks in both seed blocks.")
    say("")
    for b in BUDGETS:
        say(f"### {b} fits")
        say("")
        say("| network | " + " | ".join(R.NAMES[m] for m in METHODS) + " |")
        say("|---|" + "---|" * len(METHODS))
        low = {m: 0 for m in METHODS}
        for net in NETS:
            cells, med = [], {}
            for m in METHODS:
                runs = R.load_runs(net, m)
                vals = []
                for steps in runs:
                    mod = reported(steps, b)
                    v = base.view(net, mod)
                    if v and v["eligible"] and pbic[(net, mod["spec_hash"])] is not None:
                        vals.append(pbic[(net, mod["spec_hash"])])
                if vals:
                    med[m] = st.median(vals)
                cells.append(f"{st.median(vals):.1f} ({len(vals)}/{len(runs)})" if vals else f"– (0/{len(runs)})")
            if med:
                best = min(med.values())
                for m in med:
                    low[m] += med[m] == best
            say(f"| {net} | " + " | ".join(cells) + " |")
        say("")
        say("Networks on which the method has the lowest median PBIC (ties counted for each): "
            + ", ".join(f"{R.NAMES[m]} {low[m]}" for m in METHODS) + ". This count ignores adequacy.")
        say("")

    # ---- (b) main-table order with PBIC
    say("## 2. Order of the main table with PBIC in place of BIC (post hoc)")
    say("")
    say("Adequate models first, ordered by PBIC; then usable models that are not adequate, ordered by max|z|; then unusable ones. "
        "Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank. The rows with BIC are those of `test17_summary.md`.")
    say("")
    say("| fits | criterion | α | networks | Forge | " + " | ".join(R.NAMES[m] for m in R.BASELINES) + " | Wilcoxon p, min–max | Holm p, min–max |")
    say("|---|---|---|---|---|" + "---|" * len(R.BASELINES) + "---|---|")
    for scored_only, label in ((True, ""), (False, ", all 17 networks")):
        for b in BUDGETS:
            for alpha in S.ALPHA:
                for name, rep in (("BIC", S.Sens(S.PEN[0][1], alpha)), ("PBIC", PB(alpha, pbic))):
                    rk, forge, cells, ps, hs = T.rank_row(rep, b, scored_only)
                    say(f"| {b} | {name}{label} | {alpha:.2f} | {len(rk)} | {forge:.2f} | " + " | ".join(cells)
                        + f" | {min(ps):.4f}–{max(ps):.4f} | {min(hs):.4f}–{max(hs):.4f} |")
    say("")

    # ---- (c) rank correlation
    say("## 3. BIC and PBIC of the same models (description)")
    say("")
    say("Spearman rank correlation, within a network, over the distinct usable reported models (7 or 12 fits, all methods). "
        "BIC is the larger of the two seed blocks, as in the main table. Models with a dependence term are those for which the two can differ.")
    say("")
    say("| network | usable reported models | with a dependence term | Spearman ρ, all | Spearman ρ, with a dependence term |")
    say("|---|---|---|---|---|")
    rhos = []
    for net in NETS:
        pts = []
        for (n, h), terms in need.items():
            if n != net:
                continue
            v = base.view(net, {"spec_hash": h, "terms": terms})
            if v and v["eligible"] and v["bic"] is not None and pbic[(n, h)] is not None:
                pts.append((v["bic"], pbic[(n, h)], not all(DYAD_INDEPENDENT.match(t) for t in terms)))
        dep = [p for p in pts if p[2]]
        rho = lambda ps: spearmanr([p[0] for p in ps], [p[1] for p in ps]).statistic if len(ps) >= 3 and len({p[0] for p in ps}) > 1 and len({p[1] for p in ps}) > 1 else None
        ra, rd = rho(pts), rho(dep)
        if ra is not None:
            rhos.append(ra)
        say(f"| {net} | {len(pts)} | {len(dep)} | " + (f"{ra:.2f}" if ra is not None else "–") + " | " + (f"{rd:.2f}" if rd is not None else "–") + " |")
    say("")
    say(f"Median over the {len(rhos)} networks with a value: {st.median(rhos):.2f}; range {min(rhos):.2f} to {max(rhos):.2f}.")
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "pbic_summary.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
