#!/usr/bin/env python3
"""Sensitivity of the main table to the BIC penalty and the GOF threshold (PROTOCOL 2/6b', section 8: pre-specified
as a sensitivity analysis; run 2026-11-15 on the S_eval-L records, no refitting).

Penalties: log(dyads) [main, ergm default], log(nodes), log(edges), 2 (AIC).  Thresholds: alpha = 0.05 [main], 0.01, 0.10.
What changes: how the SAME reported models are ordered in the final evaluation (adequate first, then the criterion).
What does not change: which model each run reports.  The searches accepted edits and chose their reported model with
alpha = 0.05 and log(dyads); re-selecting under another criterion would need S_eval-L records that do not exist.

The criterion of one evaluation is  BIC + k_eff * (penalty - log(dyads)),  k_eff = (BIC + 2 loglik) / log(dyads):
the number of parameters ergm itself counted (it leaves out coefficients fixed at -Inf).  With the main settings this
reproduces the main table exactly (checked below).  Writes analysis/sensitivity.md.
"""
import math, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported

# nodes, edges, dyads: network.size / network.edgecount / network.dyadcount of data/networks/<name>.rds (read 2026-11-15)
NET = {"lazega_partners": (36, 115, 630), "lazega": (71, 892, 4970), "noordin_top": (79, 200, 3081),
       "manufacturing_emails": (167, 5783, 27722), "enron_emails": (184, 3010, 33672), "faux_mesa": (205, 203, 20910),
       "faux_dixon": (248, 1197, 61256), "faux_magnolia": (1461, 974, 1066530), "faux_desert": (107, 439, 11342),
       "uk_faculty": (81, 817, 6480), "glasgow_s50": (50, 113, 2450), "krackhardt": (21, 190, 420),
       "florentine": (16, 20, 120), "kapferer": (39, 158, 741)}
PEN = [("log(dyads) [main]", lambda n: math.log(NET[n][2])), ("log(nodes)", lambda n: math.log(NET[n][0])),
       ("log(edges)", lambda n: math.log(NET[n][1])), ("AIC", lambda n: 2.0)]
ALPHA = [0.05, 0.01, 0.10]
METHODS = [R.FORGE] + R.BASELINES


class Sens(R.Report):
    def __init__(self, pen, alpha):
        super().__init__("long")
        self.pen, self.alpha = pen, alpha

    def view(self, net, model):
        v = super().view(net, model)
        if v is None or not v["eligible"]:
            return v
        pair = self.long[(net, model["spec_hash"])]
        rs = (pair["s1"], pair["s2"])
        crit = None
        if v["bic"] is not None and all(r.get("loglik") is not None for r in rs):
            ld = math.log(NET[net][2])
            crit = max(r["bic"] + (r["bic"] + 2 * r["loglik"]) / ld * (self.pen(net) - ld) for r in rs)
        return dict(v, adequate=all(r["gof_p"] >= self.alpha for r in rs), bic=crit)


def summary(rep, nets, b, scored_only):
    rk = []
    for net in nets:
        ranks, any_adq = rep.ranks(net, b, METHODS)
        if any_adq or not scored_only:
            rk.append((net, ranks))
    ps = [R.wilcoxon([r[m] - r[R.FORGE] for _, r in rk]) for m in R.BASELINES]
    better = [sum(r[m] > r[R.FORGE] for _, r in rk) for m in R.BASELINES]
    return rk, ps, R.holm(ps), better


def main():
    out = ["# Sensitivity of the main table to the BIC penalty and the GOF threshold (S_eval-L records; run 2026-11-15)", "",
           "Pre-specified as a sensitivity analysis (PROTOCOL 2/6b′ and section 8). The same reported models are re-ordered; "
           "no model is refitted and no run reports a different model. The searches themselves used α = 0.05 and log(dyads), "
           "so this shows how much the final scoring depends on the two choices, not what the searches would have found under another rule.", ""]
    # check: main settings reproduce the main table
    base = R.Report("long")
    for b in (7, 12):
        for net in R.TEST + R.DEV:
            a, _ = base.ranks(net, b, METHODS)
            c, _ = Sens(PEN[0][1], 0.05).ranks(net, b, METHODS)
            assert all(abs(a[m] - c[m]) < 1e-9 for m in a), (net, b)
    out += ["Check: with log(dyads) and α = 0.05 the ranks equal those of the main table on every network (asserted in the script).", ""]

    for title, nets, scored_only in (("## 1. Main table (PROTOCOL 8a): test networks where some method reaches an adequate model", R.TEST, True),
                                     ("## 2. Same order scored on all ten test networks (post hoc supplement)", R.TEST, False),
                                     ("## 3. Development networks, scored ones only (listed separately)", R.DEV, True)):
        out += [title, "", "Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank.", "",
                "| b | penalty | α | networks | Forge | " + " | ".join(R.NAMES[m] for m in R.BASELINES) + " | Wilcoxon p, min–max | Holm p, min–max |",
                "|---|---|---|---|---|" + "---|" * len(R.BASELINES) + "---|---|"]
        for b in (7, 12):
            for pname, pen in PEN:
                for alpha in ALPHA:
                    rk, ps, hs, better = summary(Sens(pen, alpha), nets, b, scored_only)
                    if not rk:
                        out.append(f"| {b} | {pname} | {alpha:.2f} | 0 | – |" + " – |" * len(R.BASELINES) + " – | – |")
                        continue
                    cells = [f"{st.mean(r[m] for _, r in rk):.2f} ({w}/{len(rk)})" for m, w in zip(R.BASELINES, better)]
                    out.append(f"| {b} | {pname} | {alpha:.2f} | {len(rk)} | {st.mean(r[R.FORGE] for _, r in rk):.2f} | " + " | ".join(cells)
                               + f" | {min(ps):.3f}–{max(ps):.3f} | {min(hs):.3f}–{max(hs):.3f} |")
        out.append("")

    out += ["## 4. Reported models that are adequate, by threshold (test networks, 50 repetitions per method; the penalty does not enter)", "",
            "| b | α | " + " | ".join(R.NAMES[m] for m in METHODS) + " | scored networks |", "|---|---|" + "---|" * len(METHODS) + "---|"]
    for b in (7, 12):
        for alpha in ALPHA:
            rep = Sens(PEN[0][1], alpha)
            cnt, scored = {m: 0 for m in METHODS}, []
            for net in R.TEST:
                hit = False
                for m in METHODS:
                    for steps in R.load_runs(net, m):
                        v = rep.view(net, reported(steps, b))
                        ok = bool(v and v["eligible"] and v["adequate"])
                        cnt[m] += ok
                        hit |= ok
                if hit:
                    scored.append(net)
            out.append(f"| {b} | {alpha:.2f} | " + " | ".join(str(cnt[m]) for m in METHODS) + f" | {len(scored)}: {', '.join(scored)} |")
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "sensitivity.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
