#!/usr/bin/env python3
"""Diagnosis on the large networks (PROTOCOL change log 2026-11-17, post hoc, CPU only, no LLM call, Forge unchanged):
do Forge's proposals fail because of the mechanisms they name or because the models cannot be estimated?

Every model Forge proposed on a network is reduced by removing its dependence terms; the reduced models are evaluated
under S_eval-L and compared with the reported models of random and TPE and with the edges-only model.

  large_reduction.py build     writes data/large_reduction_models.json (reduced models, R1 and R2) and
                               data/large_stage1_models.json (Stage I candidates as fitted, five large networks)
  large_reduction.py report    writes analysis/large_reduction.md (after the S_eval-L jobs)

Proposed models of one Forge run (all three sources, fitted or not):
  a. every specification of the Stage I answer, in the pipeline's order (rank), including one the pipeline dropped;
  b. every model in the trajectory (Stage I candidates, the edges-only fallback, Stage III edits that were fitted);
  c. every Stage III edit of every Stage III answer, applied to the current model shown in that call.
Reductions (a term is removed by its family, whether or not it is on the menu):
  R1 (main)       keep edges and the attribute and covariate terms only (dyad-independent models);
  R2 (secondary)  remove only the geometrically weighted and path/triad terms; mutual and the single degree counts
                  (isolates, degree(k), idegree(k), odegree(k)) stay.
"""
import collections, glob, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported

NETS = R.LARGE + ["manufacturing_emails", "enron_emails"]
HARD = {"gwesp", "gwdsp", "dgwesp", "dgwdsp", "gwdegree", "gwidegree", "gwodegree", "twopath", "ttriple", "ctriple"}
SIMPLE_DEP = {"mutual", "isolates", "degree", "idegree", "odegree"}
INDEPENDENT = {"edges", "nodematch", "nodefactor", "nodeifactor", "nodeofactor", "nodemix", "nodecov", "nodeicov", "nodeocov",
               "absdiff", "edgecov"}
REMOVE = {"R1": HARD | SIMPLE_DEP, "R2": HARD}


def fam(t):
    return t.split("(")[0].strip()


def reduce(net, terms, rule):
    """Reduced model in library order, or None when what is left is not an admissible model."""
    sp = fe.space(net)
    ordered, error = sp.normalize([t for t in terms if fam(t) not in REMOVE[rule]])
    return None if error else tuple(ordered)


def forge_runs(net):
    """[(rep, [(origin, raw terms), ...])] for every finished Forge run; origin is stage1:<k>, fitted:<origin> or stage3_proposed."""
    out = []
    for root in R.roots(net):
        for p in sorted(glob.glob(str(Path(root) / net / R.FORGE / "rep*" / "trajectory.jsonl"))):
            P = Path(p)
            if not (P.parent / "summary.json").exists():
                continue
            props = []
            for f in sorted(glob.glob(str(P.parent / "llm_calls" / "*.json"))):
                rec = json.load(open(f))
                parsed = rec.get("parsed") or {}
                if "stage1" in Path(f).name:
                    raw = parsed.get("specifications") if isinstance(parsed.get("specifications"), list) else []
                    raw = sorted([s for s in raw if isinstance(s, dict)],
                                 key=lambda s: s.get("rank") if isinstance(s.get("rank"), int) else 99)
                    for k, s in enumerate(raw[:3], 1):
                        if isinstance(s.get("terms"), list) and all(isinstance(t, str) for t in s["terms"]):
                            props.append((f"stage1:{k}", list(s["terms"])))
                else:
                    cur = re.search(r"CURRENT MODEL \(\d+ terms, limit \d+\): (.*)\n", rec["messages"][-1]["content"]).group(1).split(" + ")
                    for ed in parsed.get("edits") or []:
                        if isinstance(ed, dict):
                            new = [t for t in cur if t != ed.get("term_removed")] + ([ed["term_added"]] if ed.get("term_added") else [])
                            props.append(("stage3_proposed", new))
            for x in map(json.loads, P.open()):
                props.append((f"fitted:{x.get('origin')}", list(x["terms"])))
            out.append((P.parent.name, props))
    return out


def check_families():
    for net in NETS:
        for t in fe.context(net)["admissible_terms"]:
            assert fam(t) in HARD | SIMPLE_DEP | INDEPENDENT, (net, t)


def build():
    check_families()
    models = {}          # (net, terms) -> set of names
    stage1 = {}
    for net in NETS:
        n_src = 0
        for rep, props in forge_runs(net):
            for origin, terms in props:
                n_src += 1
                for rule in ("R1", "R2"):
                    red = reduce(net, terms, rule)
                    if red is None:
                        print(f"  {net} {rep} {origin} {rule}: reduction not admissible, skipped: {terms}")
                        continue
                    models.setdefault((net, red), set()).add(rule)
                if net in R.LARGE and origin.startswith("fitted:llm_candidate"):
                    stage1.setdefault((net, tuple(terms)), set()).add(f"{rep}:{origin.split(':')[1]}")
        c = collections.Counter(r for (n, _), v in models.items() if n == net for r in v)
        print(f"{net}: {n_src} proposals, reduced models R1 {c['R1']}, R2 {c['R2']}, distinct {sum(n == net for n, _ in models)}; "
              f"Stage I candidates as fitted {sum(n == net for n, _ in stage1)}")
    (fe.EXP / "data" / "large_reduction_models.json").write_text(json.dumps(
        [{"network": n, "name": "reduced:" + "+".join(sorted(v)), "terms": list(t)} for (n, t), v in sorted(models.items())], indent=1) + "\n")
    (fe.EXP / "data" / "large_stage1_models.json").write_text(json.dumps(
        [{"network": n, "name": "stage1_as_fitted:" + ",".join(sorted(v)), "terms": list(t)} for (n, t), v in sorted(stage1.items())], indent=1) + "\n")
    print(f"total: {len(models)} reduced models, {len(stage1)} Stage I candidates")


# ---------------------------------------------------------------- report
def load_table():
    """S_eval-L rows of every model: the main files plus the two files of this diagnosis."""
    rep = R.Report("long")
    for label in ("s1", "s2"):
        for stem in ("largered", "largestage1"):
            path = fe.EXP / "analysis" / f"reeval_long_refs_{label}_{stem}.jsonl"
            if path.exists():
                for r in map(json.loads, path.open()):
                    rep.long.setdefault((r["network"], r["spec_hash"]), {})[label] = r
    return rep


def view(rep, net, terms):
    return rep.view(net, {"spec_hash": fe.space(net).spec_hash(list(terms)), "terms": list(terms)})


def key(v):
    if v is None or not v["eligible"]:
        return (2, 0.0)
    if v["adequate"] and v["bic"] is not None:
        return (0, float(v["bic"]))
    return (1, float(v["q"]))


def cell(v):
    if v is None:
        return "not evaluated"
    if not v["eligible"]:
        return "unusable (" + " / ".join(str(x) for x in v.get("status", ("?",))) + ")"
    return ("ADEQUATE, " if v["adequate"] else "") + f"max\\|z\\| {v['q']:,.1f}"


def short(terms):
    return " + ".join(terms).replace(", fixed=TRUE", "").replace(", levels=-1", "").replace("|", "\\|")


def comparison(rep, net, rule):
    """Groups ranked together: reduced first Stage I model of every Forge run, and the reported models of the comparison methods."""
    b = 7 if net in R.LARGE else 12
    groups = collections.OrderedDict()
    firsts = [reduce(net, next(t for o, t in props if o == "stage1:1"), rule) for _, props in forge_runs(net)]
    groups["Forge, first Stage I model, reduced"] = [(t, view(rep, net, t)) for t in firsts if t]
    for m in (["random", "tpe"] if net in R.LARGE else [R.FORGE] + R.BASELINES):
        runs = R.load_runs(net, m)
        groups[R.NAMES[m] + f", reported at {b} fits"] = [((x or {}).get("terms"), rep.view(net, x)) for x in (reported(s, b) for s in runs)]
    keys = [(g, key(v)) for g, items in groups.items() for _, v in items]
    from scipy.stats import rankdata
    distinct = sorted({k for _, k in keys})
    ranks = rankdata([distinct.index(k) for _, k in keys], method="average")
    mean = collections.defaultdict(list)
    for (g, _), r in zip(keys, ranks):
        mean[g].append(float(r))
    mean = {g: sum(v) / len(v) for g, v in mean.items()}
    red = groups["Forge, first Stage I model, reduced"]
    usable = sum(bool(v and v["eligible"]) for _, v in red)
    if all(t == ("edges",) for t, _ in red):
        verdict = "not testable (the reduced model is edges only)"
    elif any(v is None for _, v in red):
        verdict = "not evaluated yet"
    else:
        rnd, tpe = mean[R.NAMES["random"] + f", reported at {b} fits"], mean[R.NAMES["tpe"] + f", reported at {b} fits"]
        me = mean["Forge, first Stage I model, reduced"]
        if usable * 2 > len(red) and me < rnd and me < tpe:
            verdict = "supports"
        elif usable * 2 <= len(red) or (me > rnd and me > tpe):
            verdict = "does not support"
        else:
            verdict = "unclear"
    return groups, mean, verdict, len(keys)


def section_comparison(rep, rule, title):
    out = [title, ""]
    verdicts = {}
    for net in NETS:
        groups, mean, verdict, n = comparison(rep, net, rule)
        verdicts[net] = verdict
        edges = view(rep, net, ("edges",))
        out += [f"### {net}: {verdict}", "", f"Edges-only model: {cell(edges)}. {n} models ranked together (1 = best).", "",
                "| group | mean rank | usable | models (one per run) |", "|---|---|---|---|"]
        for g, items in groups.items():
            listing = collections.Counter((short(t) if t else "no model", cell(v) if t else "–") for t, v in items)
            out.append(f"| {g} | {mean[g]:.1f} | {sum(bool(v and v['eligible']) for _, v in items)}/{len(items)} | "
                       + "<br>".join(f"{c}× `{t}`: {q}" for (t, q), c in listing.items()) + " |")
        out.append("")
    return out, verdicts


def section_all(rep):
    out = ["## 3. Every reduced model (supplement; not part of the verdict)", "",
           "\"Proposals\" = how many of Forge's proposed models (all runs, fitted or not) reduce to this model under the rule. "
           "The best reduced model of a network is picked after the evaluation and is marked for description only.", ""]
    for net in NETS:
        count = {rule: collections.Counter() for rule in REMOVE}
        for _, props in forge_runs(net):
            for _, terms in props:
                for rule in REMOVE:
                    red = reduce(net, terms, rule)
                    if red:
                        count[rule][red] += 1
        models = sorted(set(count["R1"]) | set(count["R2"]), key=lambda t: key(view(rep, net, t)))
        out += [f"### {net}", "", "| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |", "|---|---|---|---|"]
        for i, t in enumerate(models):
            v = view(rep, net, t)
            mark = " **(best)**" if i == 0 and v and v["eligible"] else ""
            out.append(f"| `{short(t)}`{mark} | {count['R1'][t] or '–'} | {count['R2'][t] or '–'} | {cell(v)} |")
        out.append("")
    return out


def section_stage1(rep):
    out = ["## 4. Stage I candidates as Forge fitted them, evaluated again under S_eval-L (five large networks)", "",
           "Unreduced models. At search time none was usable. S_eval-L uses the same chain lengths as the search on the large "
           "networks; it allows 8 restarts instead of 2, takes 4000 instead of 1000 phase-3 samples and has a 12 h instead of a "
           "3 h limit per model. Statuses are those of the two seed blocks.", "",
           "| network | candidates | usable under both seed blocks | adequate | statuses (seed block 1 / 2) |", "|---|---|---|---|---|"]
    listing = []
    tot = collections.Counter()
    for net in R.LARGE:
        cands = [m["terms"] for m in json.loads((fe.EXP / "data" / "large_stage1_models.json").read_text()) if m["network"] == net]
        views = [view(rep, net, t) for t in cands]
        st = collections.Counter(" / ".join(str(x) for x in v["status"]) if v else "not evaluated" for v in views)
        tot.update(n=len(cands), usable=sum(bool(v and v["eligible"]) for v in views), adequate=sum(bool(v and v["adequate"]) for v in views))
        out.append(f"| {net} | {len(cands)} | {sum(bool(v and v['eligible']) for v in views)} | {sum(bool(v and v['adequate']) for v in views)} | "
                   + "; ".join(f"{c}× {k}" for k, c in st.most_common()) + " |")
        listing += [f"| {net} | `{short(t)}` | {cell(v)} |" for t, v in zip(cands, views)]
    out += [f"| **total** | **{tot['n']}** | **{tot['usable']}** | **{tot['adequate']}** | |", "",
            "| network | candidate | S_eval-L |", "|---|---|---|"] + listing + [""]
    return out


def report():
    rep = load_table()
    s1, v1 = section_comparison(rep, "R1", "## 1. Main comparison, R1: only edges and attribute or covariate terms are kept")
    s2, v2 = section_comparison(rep, "R2", "## 2. Secondary comparison, R2: mutual and single degree counts are kept as well")
    s3, s4 = section_all(rep), section_stage1(rep)
    testable = [n for n in R.LARGE if not v1[n].startswith("not testable")]
    sup = [n for n in testable if v1[n] == "supports"]
    pending = [n for n in NETS if "not evaluated" in v1[n] or "not evaluated" in v2[n]]
    head = ["# Diagnosis on the large networks: mechanisms or estimability?", "",
            "Post hoc (PROTOCOL change log 2026-11-17 10:57: rules and reading written before the run). CPU only, no LLM call, Forge "
            "unchanged, S_eval-L settings unchanged. Every model Forge proposed (Stage I answers, fitted models, Stage III edits, "
            "fitted or not) is reduced by removing its dependence terms; the reduced first Stage I model of every Forge run is "
            "ranked with the reported models of random and TPE (6c order under S_eval-L). A reduced model is not the product of "
            "any Forge run and is not a result of Forge.", "",
            "Rule for a network: **supports** = the reduced model is usable in most runs and its mean rank is better than that of "
            "random and of TPE; **does not support** = unusable in most runs, or mean rank worse than both; otherwise unclear. "
            "The diagnosis \"the failure is one of estimability, not of mechanism\" counts as supported when at least three of the "
            "four testable large networks support it.", ""]
    if pending or rep.missing:
        head += [f"**WARNING: evaluation not complete ({rep.missing} lookups without both seed blocks; networks: {', '.join(pending) or '–'}).**", ""]
    head += ["| network | R1 (main) | R2 (secondary) |", "|---|---|---|"] + [f"| {n} | {v1[n]} | {v2[n]} |" for n in NETS] + [
        "", f"**Verdict under the rule written before the run: {len(sup)} of the {len(testable)} testable large networks support the "
        f"diagnosis ({', '.join(sup) or 'none'}), so it is {'supported' if len(sup) >= 3 else 'NOT supported'}.**", ""]
    text = "\n".join(head + s1 + s2 + s3 + s4) + "\n"
    (fe.EXP / "analysis" / "large_reduction.md").write_text(text)
    print(text)


if __name__ == "__main__":
    {"build": build, "report": report}[sys.argv[1]]()
