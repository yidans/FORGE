#!/usr/bin/env python3
"""Main comparison (PROTOCOL sections 8 and 8a; change-log entries of 2026-11-12 19:34 and 2026-11-13 14:12).

  report.py [--out analysis/report_main.md]

Two evaluation versions:
  S_eval-L (PROTOCOL 2b, main since 2026-11-13): longer MCMC, two seed blocks, density-runaway guard, 12 h limit.
            A model is usable only if usable under both blocks; adequate only if adequate under both;
            max|z| and BIC are the worse of the two.
  S_eval   (PROTOCOL 3, original): independent refit, 5 x 100 fresh simulations, search-length MCMC.
Two analyses:
  (B) mean rank under the adequacy-then-BIC order of section 2/6c  -> MAIN TABLE under S_eval-L (section 8a)
  (A) median best-q with Wilcoxon/Holm, section 8 as written before any test result was seen -> appendix
Only (A) under S_eval was fixed before test results were seen.  (B) was added on 2026-11-12 and S_eval-L on
2026-11-13, both after test-network results had been seen; both are post hoc and are labelled so.

Networks are split into those where at least one compared method reaches an adequate model and those where
none does; the second group is described but never scored as wins or losses.
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
from analyze import reported  # noqa: E402
from reeval import best_q_model  # noqa: E402

P = fe.CONFIG["protocol_id"]
DEV = ["glasgow_s50", "krackhardt", "florentine", "kapferer"]
TEST = ["lazega_partners", "lazega", "noordin_top", "manufacturing_emails", "enron_emails", "faux_mesa", "faux_dixon",
        "faux_magnolia", "faux_desert", "uk_faculty"]
FORGE = "forge3"
BASELINES = ["stepwise", "hill_null", "rand_rand", "random", "tpe"]
ABLATION = ["llm_rand", "rand_llm3", "llm_bestof"]
NAMES = {"forge3": "Forge", "stepwise": "stepwise", "hill_null": "hill-climb from null", "rand_rand": "random local search",
         "random": "random", "tpe": "TPE", "llm_rand": "LLM start + random edits", "rand_llm3": "random start + LLM edits",
         "llm_bestof": "LLM 12 ranked"}
INF = float("inf")


def roots(net):
    return [fe.EXP / "runs" / P / "main", fe.EXP / "runs" / P / "dev"] if net in DEV else [fe.EXP / "carc_results" / "main"]


def load_runs(net, method):
    out = []
    for root in roots(net):
        for p in sorted(glob.glob(str(root / net / method / "rep*" / "trajectory.jsonl"))):
            if os.path.exists(p.replace("trajectory.jsonl", "summary.json")):
                out.append([json.loads(l) for l in open(p)])
    return out


def load_reeval():
    table = {}
    for path in glob.glob(str(fe.EXP / "analysis" / f"reeval_{P}_*.jsonl")):
        for line in open(path):
            r = json.loads(line)
            table[(r["network"], r["spec_hash"])] = r
    return table


def load_long():
    """S_eval-L: (network, spec_hash) -> {"s1": row or None, "s2": row or None}."""
    table = {}
    for label in ("s1", "s2"):
        for path in sorted((fe.EXP / "analysis").glob(f"reeval_long_{label}*.jsonl")):   # main file plus later additions
            for line in open(path):
                r = json.loads(line)
                table.setdefault((r["network"], r["spec_hash"]), {})[label] = r
    return table


def holm(pvals):
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj, running = [None] * len(pvals), 0.0
    for rank, i in enumerate(order):
        running = max(running, (len(pvals) - rank) * pvals[i])
        adj[i] = min(1.0, running)
    return adj


def wilcoxon(diffs):
    from scipy.stats import wilcoxon as w
    nz = [d for d in diffs if d != 0]
    if len(nz) < 1:
        return 1.0
    try:
        return float(w(nz, alternative="two-sided").pvalue)
    except ValueError:
        return 1.0


LARGE = ["caltech_36", "email_eu_core", "college_msg", "bitcoin_alpha", "twitch_ru"]
SOURCE_NAME = {"long": "S_eval-L (longer MCMC, two seed blocks; main evaluation since 2026-11-13, post hoc)",
               "seval": "S_eval (original: independent refit, 5 × 100 fresh simulations, search-length MCMC)",
               "search": "SEARCH-TIME seeds (testing only)"}


class Report:
    def __init__(self, source):
        self.source = source
        self.search_only = source == "search"
        self.reeval = load_reeval() if source == "seval" else {}
        self.long = load_long() if source == "long" else {}
        self.missing = 0
        self.missing_keys = set()
        self.lines = []

    def say(self, text=""):
        self.lines.append(text)

    def source_tag(self):
        return {"long": "S_eval-L", "seval": "S_eval", "search": "search seeds"}[self.source]

    # value of one model under the evaluation used for reporting
    def view(self, net, model):
        """Return dict(eligible, adequate, q, bic, q_sets, strict) for a model found during search."""
        if model is None:
            return None
        if self.search_only:
            return {"eligible": model["eligible"], "adequate": bool(model.get("adequate")), "q": model["q"],
                    "bic": model.get("bic"), "q_sets": [model["q"]], "strict": None, "terms": model["terms"]}
        if self.source == "long":
            pair = self.long.get((net, model["spec_hash"]), {})
            r1, r2 = pair.get("s1"), pair.get("s2")
            if r1 is None or r2 is None:          # not evaluated yet under one of the two seed blocks
                self.missing += 1
                self.missing_keys.add((net, model["spec_hash"]))
                return None
            both = bool(r1.get("eligible")) and bool(r2.get("eligible"))
            worse = max((r1, r2), key=lambda r: r["q"] if r.get("q") is not None else -1.0)
            bics = [r.get("bic") for r in (r1, r2)]
            return {"eligible": both, "adequate": both and bool(r1.get("adequate")) and bool(r2.get("adequate")),
                    "q": worse.get("q") if both else None,
                    "bic": max(bics) if both and all(b is not None for b in bics) else None,
                    "q_sets": [x for x in (worse.get("q_sets") or []) if x is not None] if both else [],
                    "strict": bool(r1.get("converged_strict")) and bool(r2.get("converged_strict")),
                    "terms": model["terms"], "status": (r1.get("status"), r2.get("status"))}
        r = self.reeval.get((net, model["spec_hash"]))
        if r is None:
            self.missing += 1
            self.missing_keys.add((net, model["spec_hash"]))
            return None
        return {"eligible": bool(r["eligible"]), "adequate": bool(r.get("adequate")), "q": r.get("q"), "bic": r.get("bic"),
                "q_sets": [x for x in (r.get("q_sets") or []) if x is not None], "strict": r.get("converged_strict"),
                "terms": model["terms"]}

    # ---------------- (A) section 8 as written ----------------
    def best_q(self, net, method, b):
        """Per repetition: S_eval max|z| of the search-time best-q model (inf when none is eligible)."""
        vals, cis = [], []
        for steps in load_runs(net, method):
            v = self.view(net, best_q_model(steps, b))
            if v and v["eligible"] and v["q"] is not None:
                vals.append(v["q"])
                qs = v["q_sets"]
                half = 2.776 * st.stdev(qs) / math.sqrt(len(qs)) if len(qs) > 1 else 0.0
                cis.append((v["q"] - half, v["q"] + half))
            else:
                vals.append(INF)
                cis.append((INF, INF))
        return vals, cis

    def median_with_ci(self, vals, cis):
        if not vals:
            return None, None
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        mid = order[(len(order) - 1) // 2] if len(order) % 2 else order[len(order) // 2]
        return st.median(vals) if all(math.isfinite(v) for v in vals) or sorted(vals)[len(vals) // 2] != INF else INF, cis[mid]

    def section_a(self, nets, b, label):
        self.say(f"### (A) Median best-q (PROTOCOL 8 as written), {b} fits — {label} — {self.source_tag()}")
        self.say()
        cols = [FORGE] + BASELINES
        self.say("| network | " + " | ".join(NAMES[m] for m in cols) + " | Forge vs each baseline (win/tie/loss) |")
        self.say("|---|" + "---|" * (len(cols) + 1))
        med = {m: {} for m in cols}
        outcome = {m: {"win": 0, "tie": 0, "loss": 0} for m in BASELINES}
        for net in nets:
            cells, ci = [], {}
            for m in cols:
                vals, cis = self.best_q(net, m, b)
                if not vals:
                    cells.append("not run")
                    continue
                mval, mci = self.median_with_ci(vals, cis)
                med[m][net], ci[m] = mval, mci
                cells.append("none eligible" if mval == INF else f"{mval:.2f}")
            verdicts = []
            if net in med[FORGE]:
                for m in BASELINES:
                    if net not in med[m]:
                        continue
                    f, g = med[FORGE][net], med[m][net]
                    if f == INF and g == INF:
                        v = "tie"
                    elif f != INF and g != INF and not (ci[FORGE][1] < ci[m][0] or ci[m][1] < ci[FORGE][0]):
                        v = "tie"                      # S_eval intervals overlap
                    else:
                        v = "win" if f < g else "loss"
                    outcome[m][v] += 1
                    verdicts.append(v[0].upper())
            self.say(f"| {net} | " + " | ".join(cells) + " | " + " ".join(verdicts) + " |")
        self.say()
        pv, rows = [], []
        for m in BASELINES:
            common = [n for n in nets if n in med[FORGE] and n in med[m]]
            cap = lambda x: math.log10(x) if math.isfinite(x) else 6.0
            diffs = [cap(med[m][n]) - cap(med[FORGE][n]) for n in common]
            pv.append(wilcoxon(diffs))
            rows.append((m, len(common), outcome[m]))
        adj = holm(pv) if pv else []
        self.say("| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |")
        self.say("|---|---|---|---|---|")
        for (m, n, o), p, a in zip(rows, pv, adj):
            self.say(f"| {NAMES[m]} | {n} | {o['win']} / {o['tie']} / {o['loss']} | {p:.3f} | {a:.3f} |")
        self.say()

    # ---------------- (B) post hoc: mean rank under the 6c order ----------------
    def key(self, net, steps, b):
        v = self.view(net, reported(steps, b))
        if v is None or not v["eligible"]:
            return (2, 0.0)
        if v["adequate"] and v["bic"] is not None:
            return (0, float(v["bic"]))
        return (1, float(v["q"]))

    def ranks(self, net, b, methods):
        keys = [(m, self.key(net, steps, b)) for m in methods for steps in load_runs(net, m)]
        if not keys:
            return {}, False
        distinct = sorted({k for _, k in keys})
        pos = {k: i for i, k in enumerate(distinct)}
        from scipy.stats import rankdata
        r = rankdata([pos[k] for _, k in keys], method="average")
        out = {}
        for (m, _), rank in zip(keys, r):
            out.setdefault(m, []).append(float(rank))
        return {m: st.mean(v) for m, v in out.items()}, any(k[0] == 0 for _, k in keys)

    def adequate_cell(self, net, method, b):
        runs = load_runs(net, method)
        if not runs:
            return "not run"
        views = [self.view(net, reported(s, b)) for s in runs]
        adq = [v for v in views if v and v["eligible"] and v["adequate"]]
        bic = [v["bic"] for v in adq if v["bic"] is not None]
        qs = [v["q"] for v in views if v and v["eligible"] and v["q"] is not None]
        tail = f" · {st.median(bic):.1f}" if bic else (f" (max\\|z\\| {st.median(qs):.1f})" if qs else " (none eligible)")
        return f"{len(adq)}/{len(runs)}{tail}"

    def section_b(self, nets, b, label, cols=None):
        cols = cols or [FORGE] + BASELINES
        baselines = [m for m in cols if m != FORGE]
        table, has_adequate = {}, {}
        for net in nets:
            table[net], has_adequate[net] = self.ranks(net, b, cols)
        groups = [("at least one method reaches an adequate model", [n for n in nets if has_adequate[n]], True),
                  ("no method reaches an adequate model (description only, not scored)", [n for n in nets if not has_adequate[n]], False)]
        self.say(f"### (B) Adequacy-then-BIC order, mean rank, {b} fits — {label} — {self.source_tag()}")
        self.say()
        self.say("Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).")
        self.say()
        for title, members, scored in groups:
            if not members:
                continue
            self.say(f"**Networks where {title}**")
            self.say()
            self.say("| network | " + " | ".join(NAMES[m] for m in cols) + " |")
            self.say("|---|" + "---|" * len(cols))
            for net in members:
                self.say(f"| {net} | " + " | ".join(
                    self.adequate_cell(net, m, b) + (f" [{table[net][m]:.1f}]" if m in table[net] else "") for m in cols) + " |")
            self.say()
            if not scored:
                continue
            pv, rows = [], []
            for m in baselines:
                common = [n for n in members if FORGE in table[n] and m in table[n]]
                diffs = [table[n][m] - table[n][FORGE] for n in common]
                wins, losses = sum(d > 0 for d in diffs), sum(d < 0 for d in diffs)
                pv.append(wilcoxon(diffs))
                rows.append((m, len(common), wins, len(common) - wins - losses, losses,
                             st.mean(table[n][FORGE] for n in common) if common else None,
                             st.mean(table[n][m] for n in common) if common else None))
            adj = holm(pv)
            self.say("| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |")
            self.say("|---|---|---|---|---|---|---|")
            for (m, n, w, t, l, fr, br), p, a in zip(rows, pv, adj):
                self.say(f"| {NAMES[m]} | {n} | {w} / {t} / {l} | {fr:.2f} | {br:.2f} | {p:.3f} | {a:.3f} |" if n else f"| {NAMES[m]} | 0 | – | – | – | – | – |")
            self.say()

    def strict_convergence(self, nets):
        if self.search_only:
            return
        tot = ok = 0
        for net in nets:
            for m in [FORGE] + BASELINES:
                for steps in load_runs(net, m):
                    for b in (7, 12):
                        v = self.view(net, reported(steps, b))
                        if v and v["eligible"]:
                            tot += 1
                            ok += bool(v["strict"])
        if tot:
            self.say(f"Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under {self.source_tag()}: {ok}/{tot}.")
            self.say()


def block(source, parts, title):
    """One evaluation version: the requested analyses on test and development networks."""
    rep = Report(source)
    rep.say(f"## {title}")
    rep.say()
    rep.say("Values: " + SOURCE_NAME[source] + ".")
    rep.say()
    for label, nets in (("test networks", TEST), ("development networks (listed separately, never pooled with the test networks)", DEV)):
        for b in (7, 12):
            if "A" in parts:
                rep.section_a(nets, b, label)
            if "B" in parts:
                rep.section_b(nets, b, label)
        rep.strict_convergence(nets)
    if "L" in parts:
        present = [m for m in [FORGE, "random", "tpe"] if any(load_runs(n, m) for n in LARGE)]
        rep.say("### Large networks, 7 fits (baselines: random and TPE only; description, not pooled with the small networks)")
        rep.say()
        if FORGE in present:
            rep.section_b(LARGE, 7, "large networks", cols=present)
        else:
            rep.say("Forge has not finished on the large networks. Cell: repetitions whose reported model is adequate / repetitions (median max|z| of usable reported models).")
            rep.say()
            rep.say("| network | " + " | ".join(NAMES[m] for m in present) + " |")
            rep.say("|---|" + "---|" * len(present))
            for net in LARGE:
                rep.say(f"| {net} | " + " | ".join(rep.adequate_cell(net, m, 7) for m in present) + " |")
            rep.say()
    if rep.missing:
        nets = sorted({n for n, _ in rep.missing_keys})
        rep.say(f"WARNING: {len(rep.missing_keys)} models have no complete {rep.source_tag()} record yet and were treated as missing "
                f"(networks: {', '.join(nets)}). Tables above are incomplete for these networks.")
        rep.say()
    return rep.lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--search-only", action="store_true", help="use search-time values (for testing; not for reporting)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    lines = [f"# Main comparison (protocol {P})", "",
             "Only analysis (A) under S_eval was fixed before any test result was seen (PROTOCOL 8). The adequacy-then-BIC mean rank (B) "
             "was added on 2026-11-12 and the evaluation version S_eval-L on 2026-11-13, both after test-network results had been seen "
             "(PROTOCOL 8a, 2b). Both evaluation versions are reported in full below.", ""]
    if a.search_only:
        lines += block("search", "AB", "Search-time values (testing only)")
    else:
        lines += block("long", "BL", "1. Main table: adequacy-then-BIC mean rank under S_eval-L")
        lines += block("seval", "B", "Appendix 1. The same table under the original S_eval")
        lines += block("seval", "A", "Appendix 2a. Pre-specified analysis (median best-q) under the original S_eval")
        lines += block("long", "A", "Appendix 2b. Median best-q under S_eval-L")
    text = "\n".join(lines) + "\n"
    if a.out:
        (fe.EXP / a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
