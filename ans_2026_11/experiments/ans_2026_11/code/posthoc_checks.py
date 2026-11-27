#!/usr/bin/env python3
"""Post hoc checks on the S_eval-L results (2026-11-13; description only, changes no rule).

1. How many reported models change status between S_eval and S_eval-L, by method.
2. Reported models that are usable but have no BIC, or have an infinite coefficient (ergm stores -Inf as
   about -4.5e15), by method: these are ranked below every adequate model that has a BIC.
3. The main comparison again with one change: an adequate model without a BIC is dropped to "unusable"
   (reading "finite coefficients" in PROTOCOL section 2 literally) -- to show how much the tables depend on it.

Writes analysis/posthoc_checks.md.
"""
import collections, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported

METHODS = [R.FORGE] + R.BASELINES
BUDGETS = (7, 12)


def big(row):
    return any(v is not None and abs(v) > 1e10 for v in (row.get("coefficients") or {}).values())


def main():
    long, seval = R.Report("long"), R.Report("seval")
    out = ["# Post hoc checks on S_eval-L (2026-11-13; description only)", ""]

    # ---- 1. status changes ----
    out += ["## 1. Reported models (b = 7 and 12, distinct models): S_eval versus S_eval-L", "",
            "| networks | method | models | usable in both | unusable → usable | usable → unusable | unusable in both | adequate S_eval | adequate S_eval-L |",
            "|---|---|---|---|---|---|---|---|---|"]
    for label, nets in (("test", R.TEST), ("development", R.DEV)):
        for m in METHODS + ["llm_rand"]:
            c, seen = collections.Counter(), set()
            for net in nets:
                for steps in R.load_runs(net, m):
                    for b in BUDGETS:
                        s = reported(steps, b)
                        if s is None or (net, s["spec_hash"]) in seen:
                            continue
                        seen.add((net, s["spec_hash"]))
                        a, l = seval.view(net, s), long.view(net, s)
                        if a is None or l is None:
                            c["missing"] += 1
                            continue
                        c[(bool(a["eligible"]), bool(l["eligible"]))] += 1
                        c["adq_a"] += bool(a["eligible"] and a["adequate"])
                        c["adq_l"] += bool(l["eligible"] and l["adequate"])
            if seen:
                out.append(f"| {label} | {R.NAMES.get(m, m)} | {len(seen)}" + (f" ({c['missing']} not finished)" if c["missing"] else "")
                           + f" | {c[(True, True)]} | {c[(False, True)]} | {c[(True, False)]} | {c[(False, False)]} | {c['adq_a']} | {c['adq_l']} |")

    # ---- 2. no BIC / infinite coefficient ----
    out += ["", "## 2. Reported models under S_eval-L without a BIC or with an infinite coefficient (per repetition)", "",
            "| networks | b | method | repetitions | usable | usable with an infinite coefficient | usable without BIC | adequate without BIC (ranked by max\\|z\\| below every adequate model with a BIC) |",
            "|---|---|---|---|---|---|---|---|"]
    affected = collections.defaultdict(list)
    for label, nets in (("test", R.TEST), ("development", R.DEV)):
        for b in BUDGETS:
            for m in METHODS:
                c = collections.Counter()
                for net in nets:
                    for steps in R.load_runs(net, m):
                        c["n"] += 1
                        s = reported(steps, b)
                        v = long.view(net, s)
                        if not v or not v["eligible"]:
                            continue
                        pair = long.long[(net, s["spec_hash"])]
                        c["usable"] += 1
                        c["inf"] += big(pair["s1"]) or big(pair["s2"])
                        c["nobic"] += v["bic"] is None
                        if v["adequate"] and v["bic"] is None:
                            c["adq_nobic"] += 1
                            affected[(label, b, net)].append(R.NAMES[m])
                out.append(f"| {label} | {b} | {R.NAMES[m]} | {c['n']} | {c['usable']} | {c['inf']} | {c['nobic']} | {c['adq_nobic']} |")
    out += ["", "Where the adequate models without a BIC are:", ""]
    for (label, b, net), ms in sorted(affected.items()):
        out.append(f"- {label}, b = {b}, {net}: " + ", ".join(f"{k} × {n}" for k, n in collections.Counter(ms).items()))

    # ---- 3. sensitivity: adequate without BIC counted as unusable ----
    class Strict(R.Report):
        def view(self, net, model):
            v = super().view(net, model)
            if v and v["eligible"] and v["bic"] is None:
                v = dict(v, eligible=False, adequate=False)
            return v
    class Generous(R.Report):           # bound in the other direction: best case for the affected models
        def key(self, net, steps, b):
            v = self.view(net, reported(steps, b))
            if v and v["eligible"] and v["adequate"] and v["bic"] is None:
                return (0, -R.INF)
            return super().key(net, steps, b)
    out += ["", "## 3. Sensitivity of the main comparison to the treatment of usable models without a BIC", "",
            "Three treatments: as implemented (ranked by max|z| below every adequate model with a BIC); counted as unusable; "
            "adequate ones ranked ahead of every model with a BIC (the most favourable case for the methods that report them).", ""]
    for name, cls in (("as implemented", R.Report), ("without-BIC models unusable", Strict),
                      ("adequate without-BIC models ranked first", Generous)):
        for b in BUDGETS:
            rep = cls("long")
            scored = []
            for net in R.TEST:
                ranks, any_adq = rep.ranks(net, b, METHODS)
                if any_adq:
                    scored.append((net, ranks))
            line = f"- {name}, b = {b}: {len(scored)} scored test networks; mean rank Forge {st.mean(r[R.FORGE] for _, r in scored):.2f}"
            for m in R.BASELINES:
                d = [r[m] - r[R.FORGE] for _, r in scored]
                line += f"; {R.NAMES[m]} {st.mean(r[m] for _, r in scored):.2f} (Forge better on {sum(x > 0 for x in d)}/{len(d)}, p = {R.wilcoxon(d):.3f})"
            out.append(line)
    # ---- 4. the same order scored on all ten test networks ----
    out += ["", "## 4. The adequacy-then-BIC order scored on all ten test networks (computed after the main table was seen)", "",
            "The main table (PROTOCOL 8a) scores only the networks where some method reaches an adequate model: 4 networks at b = 7, "
            "6 at b = 12. With 4 networks the smallest possible two-sided Wilcoxon p is 0.125, with 6 it is 0.031 (0.156 after Holm over "
            "five baselines), so that test cannot reach 0.05 even when Forge is better on every network. Below, the same order "
            "(inadequate models by max|z|, unusable last) is scored on all ten networks.", "",
            "| b | Forge vs | Forge better / equal / worse | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |", "|---|---|---|---|---|---|---|"]
    for b in BUDGETS:
        rep = R.Report("long")
        rk = [rep.ranks(net, b, METHODS)[0] for net in R.TEST]
        ps = [R.wilcoxon([r[m] - r[R.FORGE] for r in rk]) for m in R.BASELINES]
        for m, p, ph in zip(R.BASELINES, ps, R.holm(ps)):
            d = [r[m] - r[R.FORGE] for r in rk]
            out.append(f"| {b} | {R.NAMES[m]} | {sum(x > 0 for x in d)} / {sum(x == 0 for x in d)} / {sum(x < 0 for x in d)} | "
                       f"{st.mean(r[R.FORGE] for r in rk):.2f} | {st.mean(r[m] for r in rk):.2f} | {p:.3f} | {ph:.3f} |")
        if rep.missing_keys:
            out.append(f"| {b} | | {len(rep.missing_keys)} models not finished under S_eval-L, counted as unusable | | | | |")
    (fe.EXP / "analysis" / "posthoc_checks.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
