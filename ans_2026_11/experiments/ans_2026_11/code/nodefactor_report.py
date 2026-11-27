#!/usr/bin/env python3
"""Diagnosis (PROTOCOL change log 2026-11-16, post hoc, existing records only): does Forge use attribute main effects?

A main effect is a term that makes ties more or less likely for nodes with a given attribute value, whoever the other
node is: nodefactor / nodeifactor / nodeofactor (categorical) and nodecov / nodeicov / nodeocov (numeric).  RQ4 showed
that on Faux Dixon and Faux Desert Forge never reports the nodefactor terms of the generating model.  This script counts,
on every real network and on the synthetic test set, how often main effects are proposed (Stage I), fitted at any point
of a run, and reported, for Forge and for the baselines.  Writes analysis/nodefactor_diagnosis.md.
"""
import collections, csv, glob, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported
from rq4_overlap import REF

MAIN = ("nodefactor", "nodeifactor", "nodeofactor", "nodecov", "nodeicov", "nodeocov")


def fam(t):
    return t.split("(")[0]


def has_main(terms):
    return any(fam(t) in MAIN for t in terms)


def frac(k, n):
    return f"{k}/{n}" if n else "–"


def real():
    out = ["## Real networks", "",
           "Forge: 5 repetitions per network (3 on the five large networks). Baselines: the five search baselines pooled "
           "(25 runs; on the large networks only random and TPE were run, 6 runs). "
           "Reported model = the one each run selected during search, at b = 12 (b = 7 on the five large networks). "
           "\"Reference\" = the published or generating model where the protocol has one.", "",
           "| network | main-effect terms in the library (of all terms) | reference has main effects | Forge: first Stage I candidate | "
           "Forge: any of the Stage I candidates | Forge: fitted at least once in the run | Forge: share of all fits | Forge: reported | "
           "baselines: share of all fits | baselines: reported | LLM start + random edits: reported |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = collections.Counter()
    for net in R.DEV + R.TEST + R.LARGE:
        lib = fe.context(net)["admissible_terms"]
        n_main = sum(fam(t) in MAIN for t in lib)
        b = 7 if net in R.LARGE else 12
        ref = REF.get(net)
        ref_cell = "no reference" if ref is None else ("yes: " + ", ".join(t for t in ref if fam(t) in MAIN) if has_main(ref) else "no")
        fr = R.load_runs(net, R.FORGE)
        first = sum(has_main(s[0]["terms"]) for s in fr if s and s[0].get("origin") == "llm_candidate1")
        anyc = sum(any(has_main(x["terms"]) for x in s if str(x.get("origin", "")).startswith("llm_candidate")) for s in fr)
        fitted = sum(any(has_main(x["terms"]) for x in s) for s in fr)
        f_fits = sum(has_main(x["terms"]) for s in fr for x in s)
        f_all = sum(len(s) for s in fr)
        f_rep = [reported(s, b) for s in fr]
        rep_f = sum(bool(x) and has_main(x["terms"]) for x in f_rep)
        br = [s for m in R.BASELINES for s in R.load_runs(net, m)]
        b_fits = sum(has_main(x["terms"]) for s in br for x in s[:b])
        b_all = sum(len(s[:b]) for s in br)
        rep_b = sum(bool(x := reported(s, b)) and has_main(x["terms"]) for s in br)
        lr = R.load_runs(net, "llm_rand")
        rep_l = sum(bool(x := reported(s, b)) and has_main(x["terms"]) for s in lr)
        if n_main:
            for k, v in (("nets", 1), ("first", first), ("anyc", anyc), ("fitted", fitted), ("runs", len(fr)), ("f_fits", f_fits),
                         ("f_all", f_all), ("rep_f", rep_f), ("b_fits", b_fits), ("b_all", b_all), ("rep_b", rep_b), ("b_runs", len(br)),
                         ("rep_l", rep_l), ("l_runs", len(lr))):
                tot[k] += v
        pct = lambda k, n: f"{100 * k / n:.0f}% ({k}/{n})" if n else "–"
        out.append(f"| {net} | {n_main} of {len(lib)} | {ref_cell} | {frac(first, len(fr))} | {frac(anyc, len(fr))} | {frac(fitted, len(fr))} | "
                   f"{pct(f_fits, f_all)} | {frac(rep_f, len(fr))} | {pct(b_fits, b_all)} | {frac(rep_b, len(br))} | {frac(rep_l, len(lr))} |")
    t = tot
    out.append(f"| **{t['nets']} networks whose library has main effects** | | | {frac(t['first'], t['runs'])} | {frac(t['anyc'], t['runs'])} | "
               f"{frac(t['fitted'], t['runs'])} | {100 * t['f_fits'] / t['f_all']:.0f}% ({t['f_fits']}/{t['f_all']}) | {frac(t['rep_f'], t['runs'])} | "
               f"{100 * t['b_fits'] / t['b_all']:.0f}% ({t['b_fits']}/{t['b_all']}) | {frac(t['rep_b'], t['b_runs'])} | {frac(t['rep_l'], t['l_runs'])} |")
    out.append("")
    # where the reference has main effects: which ones does anybody report
    out += ["### Networks whose reference model has main effects: what was reported (b = 12)", "",
            "| network | reference main effects | Forge reported (of 5) | baselines reported (of 25) |", "|---|---|---|---|"]
    for net in R.DEV + R.TEST:
        ref = REF.get(net)
        if not ref or not has_main(ref):
            continue
        def counts(runs):
            c = collections.Counter()
            for s in runs:
                x = reported(s, 12)
                c.update(t for t in (x["terms"] if x else []) if fam(t) in MAIN)
            return "; ".join(f"{k} ×{v}" for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))) or "none"
        out.append(f"| {net} | {', '.join(t for t in ref if fam(t) in MAIN)} | {counts(R.load_runs(net, R.FORGE))} | "
                   f"{counts([s for m in R.BASELINES for s in R.load_runs(net, m)])} |")
    out.append("")
    # what happens to the main-effect models Forge does fit
    rows = collections.Counter()
    for net in R.DEV + R.TEST + R.LARGE:
        for s in R.load_runs(net, R.FORGE):
            for x in s:
                k = "main" if has_main(x["terms"]) else "other"
                rows[(k, "n")] += 1
                rows[(k, "usable")] += bool(x["eligible"])
                rows[(k, "adequate")] += bool(x.get("adequate"))
    out += ["### Forge's fits with and without a main effect, all real networks, search-time verdict", "",
            "| | fits | usable | adequate |", "|---|---|---|---|"]
    for k, name in (("main", "with a main effect"), ("other", "without")):
        n = rows[(k, "n")]
        out.append(f"| {name} | {n} | {rows[(k, 'usable')]} ({100 * rows[(k, 'usable')] / max(1, n):.0f}%) | "
                   f"{rows[(k, 'adequate')]} ({100 * rows[(k, 'adequate')] / max(1, n):.0f}%) |")
    by_net = collections.Counter()
    for net in R.DEV + R.TEST + R.LARGE:
        by_net[net] = sum(has_main(x["terms"]) for s in R.load_runs(net, R.FORGE) for x in s)
    top = by_net.most_common(3)
    out += ["", f"The two rows are not comparable network by network: {sum(v for _, v in top)} of the {rows[('main', 'n')]} fits with a main effect "
            f"come from {', '.join(f'{k} ({v})' for k, v in top)}, three small networks on which most models are usable.", ""]
    # added 2026-11-17: Stage III proposals by whether the run already had an adequate model
    c = collections.Counter()
    for net in R.DEV + R.TEST + R.LARGE:
        for s in R.load_runs(net, R.FORGE):
            had = False
            for x in s:
                if x.get("origin") == "llm_edit":
                    c[(had, "n")] += 1
                    c[(had, "main")] += has_main(x["terms"])
                had = had or bool(x.get("adequate"))
    out += ["### Forge's Stage III fits, by whether the run already had an adequate model (added 2026-11-17)", "",
            "Search-time verdict; a fit counts as \"with a main effect\" when the fitted model contains one.", "",
            "| when the edit was proposed | Stage III fits | with a main effect |", "|---|---|---|"]
    for had, name in ((True, "the run already had an adequate model"), (False, "no adequate model yet")):
        out.append(f"| {name} | {c[(had, 'n')]} | {c[(had, 'main')]} ({100 * c[(had, 'main')] / max(1, c[(had, 'n')]):.0f}%) |")
    out += ["", "The Stage III prompt has two branches. While the current model is not adequate it asks for a term for the "
            "statistic family with the largest residuals and states that \"attribute and covariate terms rarely repair a structural "
            "misfit on their own\"; only once the model is adequate does it ask for mechanisms \"that the domain description or the "
            "attribute and dyadic-covariate evidence points to\". The goodness-of-fit statistics are degree, shared partners and "
            "geodesic distance, so no residual points to an attribute either. On a network where no model becomes adequate "
            "(all five large networks, Faux Magnolia, Faux Dixon, Enron, UK faculty), Stage III therefore never tries a main effect.", ""]
    out += ["### What Forge is shown about an attribute (reading of the inputs, not a test)", "",
            "For a categorical attribute the evidence given to Stage I is: the number of nodes per level, the share of ties within a "
            "level, the share expected by chance, and their ratio. For a numeric attribute: mean, sd, min, median, max. "
            "Nothing in the evidence says whether nodes with a given value have more or fewer ties (for example mean degree per "
            "level, or the correlation between a numeric attribute and degree). Homophily therefore has a statistic that points to "
            "it and a main effect has none; Stage I can only propose a main effect from the description. "
            "Forge is frozen, so this is recorded as a limitation and not changed.", ""]
    return out


def synthetic():
    truth = {r["network"]: r for r in csv.DictReader(open(fe.EXP / "data" / "synthetic3_truth_test_n120.csv"))}
    assert not any(has_main([t.strip() for t in r["true_terms"].split("|")]) for r in truth.values())
    out = ["## Synthetic test set (120 nodes, replicates 01-06)", "",
           "No generating model contains a main effect, so the synthetic set cannot show whether Forge would recover one. "
           "The library offers two main-effect terms per network (`nodecov` on the two numeric attributes; there is no "
           "`nodefactor`). Every main effect reported here is therefore a false positive.", "",
           "| method | description | runs | first Stage I candidate has a main effect | fitted at least once | share of all fits | reported, b = 7 | reported, b = 12 |",
           "|---|---|---|---|---|---|---|---|"]
    runs = collections.defaultdict(list)
    for p in sorted(glob.glob(str(fe.EXP / "carc_results" / "syntest" / "syn3_test_*" / "*" / "rep*" / "trajectory.jsonl"))):
        P = Path(p)
        net, method = P.parts[-4], P.parts[-3]
        if net not in truth or int(truth[net]["replicate"]) > 6 or not (P.parent / "summary.json").exists():
            continue
        runs[(method, truth[net]["condition"])].append([json.loads(l) for l in P.open()])
    for (method, cond), rs in sorted(runs.items()):
        llm = [s for s in rs if s and s[0].get("origin") == "llm_candidate1"]
        first = frac(sum(has_main(s[0]["terms"]) for s in llm), len(llm)) if llm else "–"
        fits, allf = sum(has_main(x["terms"]) for s in rs for x in s), sum(len(s) for s in rs)
        rep = lambda b: frac(sum(bool(x := reported(s, b)) and has_main(x["terms"]) for s in rs), len(rs))
        out.append(f"| {R.NAMES.get(method, method)} | {cond} | {len(rs)} | {first} | {frac(sum(any(has_main(x['terms']) for x in s) for s in rs), len(rs))} | "
                   f"{100 * fits / max(1, allf):.0f}% ({fits}/{allf}) | {rep(7)} | {rep(12)} |")
    out.append("")
    return out


def main():
    out = ["# Diagnosis: attribute main effects (nodefactor / nodecov families) in Forge's models", "",
           "Post hoc, from existing runs only (PROTOCOL change log 2026-11-16). A main effect makes ties more or less likely for "
           "nodes with a given attribute value: `nodefactor`, `nodeifactor`, `nodeofactor`, `nodecov`, `nodeicov`, `nodeocov`. "
           "All counts use the search-time records; nothing is re-estimated.", ""]
    out += real() + synthetic()
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "nodefactor_diagnosis.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
