#!/usr/bin/env python3
"""RQ4 (PROTOCOL sections 1 and 7): are the mechanisms in the reported models closer to the published / generating
model than those of the search baselines?  Networks: Lazega partners and the four Faux networks (all test networks).

Level 1 (PROTOCOL 7): a mechanism is a term family plus its attribute; decay values and diff variants are not
distinguished.  Two equivalences are needed on the directed networks and were fixed on 2026-11-15, before this
analysis was run: nodeifactor / nodeofactor count as nodefactor (the library has no nodefactor for directed networks),
and dgwesp counts as gwesp.
Level 2 (coarser; defined 2026-11-15, not in the protocol; supplement): homophily:<attribute> (nodematch, nodemix,
absdiff), activity:<attribute> (nodefactor, nodeifactor, nodeofactor, nodecov), reciprocity (mutual), closure (gwesp,
dgwesp, ttriple, ctriple), degree (gwdegree, gwidegree, gwodegree, degree, idegree, odegree, isolates), two-path
(gwdsp, twopath).

The metrics (precision, recall, exact match as for the synthetic sets; Jaccard as a single summary) were chosen on
2026-11-15; the protocol fixes the networks, the reference models and the level of comparison, not the metric.
The reported model is the one each run selected during search; how many of them are usable under S_eval-L is shown.
Writes analysis/rq4_mechanisms.md.  Description only: five networks cannot give a Wilcoxon p below 0.0625.
"""
import collections, json, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported
from recovery import mech

NETS = ["lazega_partners", "faux_mesa", "faux_magnolia", "faux_dixon", "faux_desert"]
METHODS = [R.FORGE] + R.BASELINES + ["llm_rand"]
# ergm help pages faux.dixon.high and faux.desert.high (ergm 4.9.0, read 2026-11-15): the same formula for both;
# idegree(0:1), odegree(0:1), gwesp(0.1) and bd(maxout=10) cannot be expressed in the library, so the model is not
# evaluated, only compared at the mechanism level.
ADD_HEALTH_DIRECTED = ["edges", "mutual", 'absdiff("grade")', 'nodefactor("race")', 'nodefactor("grade")', 'nodefactor("sex")',
                       'nodematch("race", diff=TRUE)', 'nodematch("grade", diff=TRUE)', 'nodematch("sex")',
                       "idegree(0:1)", "odegree(0:1)", "gwesp(decay=0.1, fixed=TRUE)"]
REF = {r["network"]: r["terms"] for r in json.loads((fe.EXP / "data" / "reference_models.json").read_text())}
REF["faux_dixon"] = REF["faux_desert"] = ADD_HEALTH_DIRECTED
SOURCE = {"lazega_partners": "published model", "faux_mesa": "generating model, 10 terms (above the cap of 8)",
          "faux_magnolia": "generating model", "faux_dixon": "generating model, not expressible in the library",
          "faux_desert": "generating model, not expressible in the library"}

EQUIV = {"nodeifactor": "nodefactor", "nodeofactor": "nodefactor", "dgwesp": "gwesp"}
CLASS = {**{f: "homophily" for f in ("nodematch", "nodemix", "absdiff")},
         **{f: "activity" for f in ("nodefactor", "nodeifactor", "nodeofactor", "nodecov")},
         "mutual": "reciprocity", **{f: "closure" for f in ("gwesp", "dgwesp", "ttriple", "ctriple")},
         **{f: "degree" for f in ("gwdegree", "gwidegree", "gwodegree", "degree", "idegree", "odegree", "isolates")},
         "gwdsp": "two-path", "twopath": "two-path"}
ATTR_CLASSES = ("homophily", "activity")


def level1(term):
    m = mech(term)
    fam, _, attr = m.partition(":")
    if fam == "dgwesp":
        return "gwesp"
    return EQUIV.get(fam, fam) + (":" + attr if attr else "")


def level2(term):
    fam, _, attr = mech(term).partition(":")
    c = CLASS[fam]
    return c + (":" + attr if c in ATTR_CLASSES else "")


def mset(terms, level):
    return {level(t) for t in terms if t != "edges"}


def score(runs_models, ref):
    """runs_models: list of term lists or None.  Micro precision / recall, mean Jaccard, exact matches, mean size."""
    tp = fp = fn = ex = 0
    jac, size = [], []
    for got in runs_models:
        if got is None:
            fn += len(ref); jac.append(0.0); continue
        tp += len(got & ref); fp += len(got - ref); fn += len(ref - got)
        ex += got == ref
        jac.append(len(got & ref) / len(got | ref) if got | ref else 1.0)
        size.append(len(got))
    return {"prec": tp / (tp + fp) if tp + fp else None, "rec": tp / (tp + fn) if tp + fn else None,
            "jac": st.mean(jac) if jac else None, "exact": ex, "n": len(runs_models), "size": st.mean(size) if size else 0.0}


def f(x):
    return "–" if x is None else f"{x:.2f}"


def main():
    long = R.Report("long")
    out = ["# RQ4: mechanisms of the reported models against the published / generating model (run 2026-11-15)", "",
           "Description only. Level 1 is the comparison fixed in PROTOCOL 7 (term family + attribute); level 2 is a coarser grouping "
           "defined on 2026-11-15. Precision = share of a method's mechanisms that are in the reference; recall = share of the "
           "reference's mechanisms that the method has; both pooled over the 5 repetitions. Jaccard = mean over repetitions "
           "(a repetition without a reported model counts 0). `edges` is left out on both sides.", ""]
    jac = {lv: {b: collections.defaultdict(dict) for b in (7, 12)} for lv in (1, 2)}
    for net in NETS:
        ref1, ref2 = mset(REF[net], level1), mset(REF[net], level2)
        out += [f"## {net} — {SOURCE[net]}", "", f"Reference, level 1 ({len(ref1)}): " + ", ".join(sorted(ref1)) + ".",
                f"Reference, level 2 ({len(ref2)}): " + ", ".join(sorted(ref2)) + ".", "",
                "| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |",
                "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        rows = []
        for m in METHODS:
            runs = R.load_runs(net, m)
            if not runs:
                continue
            if m == R.FORGE:
                first = [s[0]["terms"] for s in runs if s and s[0].get("origin") == "llm_candidate1"]
                rows.append(("Forge, first Stage I candidate (before any fit)", 1, None, first))
            for b in (7, 12):
                models = [reported(s, b) for s in runs]
                usable = sum(bool((v := long.view(net, x)) and v["eligible"]) for x in models if x)
                rows.append((R.NAMES[m], b, f"{usable}/{len(runs)}", [x["terms"] if x else None for x in models]))
                jac[1][b][m][net] = score([mset(t, level1) if t else None for t in rows[-1][3]], ref1)["jac"]
                jac[2][b][m][net] = score([mset(t, level2) if t else None for t in rows[-1][3]], ref2)["jac"]
        for name, b, usable, terms in rows:
            s1 = score([mset(t, level1) if t else None for t in terms], ref1)
            s2 = score([mset(t, level2) if t else None for t in terms], ref2)
            out.append(f"| {name} | {b} | {usable or '–'} | {s1['size']:.1f} | {f(s1['prec'])} | {f(s1['rec'])} | {f(s1['jac'])} | {s1['exact']}/{s1['n']} | "
                       f"{f(s2['prec'])} | {f(s2['rec'])} | {f(s2['jac'])} | {s2['exact']}/{s2['n']} |")
        # which mechanisms Forge reports
        cnt = collections.Counter()
        runs = R.load_runs(net, R.FORGE)
        for s in runs:
            x = reported(s, 12)
            cnt.update(mset(x["terms"], level1) if x else [])
        out += ["", f"Forge, b = 12, mechanisms over {len(runs)} repetitions (level 1): "
                + "; ".join(f"{k} ×{v}" + ("" if k in ref1 else " (not in reference)") for k, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])))
                + ". Reference mechanisms never reported: " + (", ".join(sorted(ref1 - set(cnt))) or "none") + ".", ""]
    out += ["## Summary over the five networks: mean Jaccard, and on how many networks Forge is higher", ""]
    for lv in (1, 2):
        out += [f"**Level {lv}**", "", "| b | " + " | ".join(R.NAMES[m] for m in METHODS) + " |", "|---|" + "---|" * len(METHODS)]
        for b in (7, 12):
            cells = []
            for m in METHODS:
                v = jac[lv][b][m]
                mean = st.mean(v[n] for n in NETS if n in v)
                if m == R.FORGE:
                    cells.append(f"{mean:.2f}")
                else:
                    common = [n for n in NETS if n in v]
                    hi = sum(jac[lv][b][R.FORGE][n] > v[n] for n in common)
                    eq = sum(jac[lv][b][R.FORGE][n] == v[n] for n in common)
                    cells.append(f"{mean:.2f} (Forge higher {hi}, equal {eq}, lower {len(common) - hi - eq} of {len(common)})")
            out.append(f"| {b} | " + " | ".join(cells) + " |")
        out.append("")
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "rq4_mechanisms.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
