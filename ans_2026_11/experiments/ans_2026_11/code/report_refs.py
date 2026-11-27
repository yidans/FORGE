#!/usr/bin/env python3
"""Reference models and oracle under S_eval-L (PROTOCOL 8a): how far is each method from them?

Reads analysis/reeval_long_s{1,2}.jsonl (reported models), analysis/reeval_long_refs_s{1,2}.jsonl (reference
models), analysis/exhaustive_long_<net>_s{1,2}*.jsonl (every specification of Florentine and Kapferer).
Writes analysis/report_references.md.  Description only: Florentine and Kapferer are development networks.
"""
import bisect, glob, json, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
import report as R

A = fe.EXP / "analysis"
METHODS = [R.FORGE] + R.BASELINES


def pairs(pattern):
    out = {}
    for lab in ("s1", "s2"):
        for path in glob.glob(str(A / pattern.format(lab=lab))):
            for line in open(path):
                r = json.loads(line)
                out.setdefault((r["network"], r["spec_hash"]), {})[lab] = r
    return out


def merged(pair):
    """Both seed blocks -> one view; None when a block is missing."""
    r1, r2 = pair.get("s1"), pair.get("s2")
    if r1 is None or r2 is None:
        return None
    both = bool(r1.get("eligible")) and bool(r2.get("eligible"))
    bics = [r.get("bic") for r in (r1, r2)]
    return {"eligible": both, "adequate": both and bool(r1.get("adequate")) and bool(r2.get("adequate")),
            "q": max(r1["q"], r2["q"]) if both else None,
            "bic": max(bics) if both and all(b is not None for b in bics) else None,
            "terms": r1["terms"], "status": (r1.get("status"), r2.get("status"))}


def key(v):
    if v is None or not v["eligible"]:
        return (2, 0.0)
    if v["adequate"] and v["bic"] is not None:
        return (0, float(v["bic"]))
    return (1, float(v["q"]))


def show(v):
    if v is None:
        return "not evaluated yet"
    if not v["eligible"]:
        return "unusable (" + " / ".join(str(x) for x in v["status"]) + ")"
    bic = f", BIC {v['bic']:.1f}" if v["bic"] is not None else ", no BIC (infinite coefficient)"
    return ("adequate" if v["adequate"] else "usable, not adequate") + f", max\\|z\\| {v['q']:.2f}" + bic


def short(terms):
    return " + ".join(t.replace("(decay=", "(").replace(", fixed=TRUE", "") for t in terms)


def main():
    long_tab = pairs("reeval_long_{lab}*.jsonl")
    out = ["# Reference models and oracle under S_eval-L", "",
           "Description only. Order: adequate models by BIC, then usable-but-inadequate models by max|z|, unusable last "
           "(PROTOCOL 2/6c). A model counts as usable or adequate only if it is so under both seed blocks.", ""]
    # ---------- reference models
    refs = pairs("reeval_long_refs_{lab}.jsonl")
    spec = {}
    for ref in json.loads((fe.EXP / "data" / "reference_models.json").read_text()):
        sp = fe.space(ref["network"]); sp.max_terms = 10 ** 6
        ordered, err = sp.normalize(ref["terms"])
        if not err:
            spec[ref["network"]] = (ref["name"], ordered, sp.spec_hash(ordered))
    out += ["## 1. Reference models", ""]
    for net, (name, terms, h) in spec.items():
        v = merged(refs.get((net, h), {}))
        out += [f"**{net}** — {name}: `{short(terms)}` → {show(v)}", "",
                "| method | b | reported models better than / equal to / worse than the reference (5 repetitions) | reported model, median |",
                "|---|---|---|---|"]
        for m in METHODS:
            runs = R.load_runs(net, m)
            for b in (7, 12):
                views = [merged(long_tab.get((net, (reported(s, b) or {}).get("spec_hash")), {})) if reported(s, b) else {"eligible": False, "status": ("none", "none")} for s in runs]
                if not runs:
                    continue
                if any(x is None for x in views) or v is None:
                    out.append(f"| {R.NAMES[m]} | {b} | not evaluated yet | |")
                    continue
                ks = [key(x) for x in views]
                better, equal = sum(k < key(v) for k in ks), sum(k == key(v) for k in ks)
                n_adq = sum(x["eligible"] and x["adequate"] for x in views)     # same count as the main table
                adq = [x["bic"] for x in views if x["eligible"] and x["adequate"] and x["bic"] is not None]
                qs = [x["q"] for x in views if x["eligible"]]
                med = f"{n_adq}/{len(runs)} adequate" + (f" ({n_adq - len(adq)} without BIC)" if n_adq > len(adq) else "") + (
                    f", median BIC {st.median(adq):.1f}" if adq else (f", median max\\|z\\| {st.median(qs):.2f}" if qs else ", none usable"))
                out.append(f"| {R.NAMES[m]} | {b} | {better} / {equal} / {len(ks) - better - equal} | {med} |")
        out.append("")
    out += ["Not evaluated: the Faux Dixon and Faux Desert generating models (ergm documentation) need `idegree(0:1)`, `odegree(0:1)`, "
            "`gwesp(0.1)` and the constraint `bd(maxout=10)`, none of which the library can express.", ""]
    # ---------- oracle
    out += ["## 2. Oracle: every specification of the network", ""]
    for net in ("florentine", "kapferer"):
        ex = pairs(f"exhaustive_long_{net}_{{lab}}*.jsonl")
        total = len(fe.space(net).enumerate())
        views = {k: merged(p) for k, p in ex.items()}
        done = {k: v for k, v in views.items() if v is not None}
        out += [f"### {net}: {total} specifications, {len(done)} evaluated under both seed blocks", ""]
        if not done:
            out += ["Not available yet.", ""]
            continue
        keys = sorted(key(v) for v in done.values())
        n_us = sum(v["eligible"] for v in done.values()); n_ad = sum(v["eligible"] and v["adequate"] for v in done.values())
        best = min(done.values(), key=key)
        out += [f"Usable: {n_us} ({100 * n_us / len(done):.1f}%). Adequate: {n_ad} ({100 * n_ad / len(done):.1f}%). "
                f"Best under the 6c order: `{short(best['terms'])}` → {show(best)}.", "",
                "| method | b | repetitions | reported model adequate | median BIC gap to the best model (adequate ones) | median percentile among all specifications (0 = best) | repetitions that found the best model |",
                "|---|---|---|---|---|---|---|"]
        for m in METHODS:
            runs = R.load_runs(net, m)
            for b in (7, 12):
                if not runs:
                    continue
                vs = []
                for s in runs:
                    r = reported(s, b)
                    vs.append(views.get((net, r["spec_hash"])) if r else {"eligible": False, "status": ("none", "none")})
                if any(x is None for x in vs):
                    out.append(f"| {R.NAMES[m]} | {b} | {len(runs)} | not evaluated yet | | | |")
                    continue
                pct = [100 * bisect.bisect_left(keys, key(x)) / len(keys) for x in vs]
                gaps = [x["bic"] - best["bic"] for x in vs if x["eligible"] and x["adequate"] and x["bic"] is not None and best.get("bic") is not None]
                out.append(f"| {R.NAMES[m]} | {b} | {len(runs)} | {sum(x['eligible'] and x['adequate'] for x in vs)} | "
                           f"{st.median(gaps):.1f}" + ("" if gaps else "") + f" | {st.median(pct):.1f} | {sum(key(x) == key(best) for x in vs)} |"
                           if gaps else f"| {R.NAMES[m]} | {b} | {len(runs)} | 0 | – | {st.median(pct):.1f} | 0 |")
        out.append("")
    (A / "report_references.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
