#!/usr/bin/env python3
"""Florentine and Kapferer: are the reported models local optima under single edits?

  python3 code/local_optimum_oracle.py     -> analysis/local_optimum_oracle.md

Post hoc (rules: analysis/paper_summaries_spec_2026-11-17.md, section D).  Uses the exhaustive S_eval-L
evaluation of every specification of the two networks (analysis/exhaustive_long_*), the 6c order and the
single edits of space.py (add, remove or replace one term, result still in the space).  Nothing is refitted.
Both networks are development networks; description only.
"""
import statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported
import report as R
import report_refs as RR

NETS = ("florentine", "kapferer")
PLAN = [(R.FORGE, (7, 12))] + [(m, (7, 12, 50)) for m in R.BASELINES]


def landscape(net):
    sp = fe.space(net)
    specs = sp.enumerate()
    ex = RR.pairs(f"exhaustive_long_{net}_{{lab}}*.jsonl")
    key, fs_of = {}, {}
    for terms in specs:
        h = sp.spec_hash(terms)
        v = RR.merged(ex.get((net, h), {}))
        fs = frozenset(terms)
        key[fs] = RR.key(v)            # (0, BIC) adequate, (1, max|z|) usable, (2, 0) unusable or not evaluated
        fs_of[h] = fs
    optional = sp.optional

    def neighbours(fs):
        out = []
        absent = [t for t in optional if t not in fs]
        for a in absent:
            c = fs | {a}
            if c in key: out.append(c)
        for r in fs:
            if r == "edges":
                continue
            base = fs - {r}
            if base in key: out.append(base)
            for a in absent:
                c = base | {a}
                if c in key: out.append(c)
        return out

    # check the fast neighbour generation against space.py on a sample
    for terms in specs[:: max(1, len(specs) // 200)]:
        ref = {frozenset(c) for _, c in sp.neighbors(terms)}
        assert ref == set(neighbours(frozenset(terms))), terms
    nb = {fs: neighbours(fs) for fs in key}
    best = min(key, key=lambda f: key[f])
    better = {fs: [c for c in nb[fs] if key[c] < key[fs]] for fs in key}
    # reach[fs]: a path of strictly improving single edits leads to the global best
    reach, steep = {}, {}
    for fs in sorted(key, key=lambda f: key[f]):
        reach[fs] = (key[fs] == key[best]) or any(reach[c] for c in better[fs])
        if not better[fs]:
            steep[fs] = fs
        else:
            steep[fs] = steep[min(better[fs], key=lambda c: key[c])]
    return sp, key, fs_of, nb, better, reach, steep, best


def main():
    out = ["# Florentine and Kapferer: local optima under single edits (exhaustive S_eval-L evaluation)", "",
           "Post hoc (rules written before the run: `paper_summaries_spec_2026-11-17.md`, section D). Development networks; description "
           "only. Order: PROTOCOL 2/6c (adequate models by BIC, then usable models by max|z|, unusable last), a model usable or adequate "
           "only if so under both seed blocks. A single edit adds, removes or replaces one term and stays in the specification space "
           "(`space.py`). A specification is a **local optimum** when no single edit gives a strictly better model; an **improving path** is "
           "a sequence of single edits each strictly better than the model before it. All search methods accept an edit only when it is "
           "strictly better, so a run that sits on a local optimum other than the best model cannot leave it.", ""]
    for net in NETS:
        sp, key, fs_of, nb, better, reach, steep, best = landscape(net)
        usable = [f for f in key if key[f][0] < 2]
        loc = [f for f in usable if not better[f]]
        loc_not_best = [f for f in loc if key[f] != key[best]]
        show = lambda f: " + ".join(t.replace("(decay=", "(").replace(", fixed=TRUE", "") for t in sorted(f, key=lambda t: sp.admissible.index(t)))
        out += [f"## {net}", "",
                f"{len(key)} specifications, {len(usable)} usable, {sum(key[f][0] == 0 for f in key)} adequate with a BIC. Best model: `{show(best)}`. "
                f"Single edits per specification: median {st.median(len(v) for v in nb.values()):.0f} (range {min(len(v) for v in nb.values())}–{max(len(v) for v in nb.values())}).", "",
                "| quantity | count |", "|---|---|",
                f"| usable specifications that are local optima | {len(loc)} of {len(usable)} |",
                f"| of these, not the best model | {len(loc_not_best)} |",
                f"| usable specifications with an improving path to the best model | {sum(reach[f] for f in usable)} of {len(usable)} ({100 * sum(reach[f] for f in usable) / len(usable):.1f}%) |",
                f"| usable specifications from which steepest ascent (always the best single edit) ends at the best model | {sum(key[steep[f]] == key[best] for f in usable)} of {len(usable)} ({100 * sum(key[steep[f]] == key[best] for f in usable) / len(usable):.1f}%) |",
                f"| all specifications (unusable ones included) with an improving path to the best model | {sum(reach.values())} of {len(key)} |", ""]
        if loc_not_best:
            out += ["Local optima other than the best model (best first; at most 12 shown):", ""]
            for f in sorted(loc_not_best, key=lambda f: key[f])[:12]:
                k = key[f]
                out.append(f"- `{show(f)}`: " + (f"adequate, BIC {k[1]:.1f}" if k[0] == 0 else f"usable, not adequate or without BIC, max\\|z\\| {k[1]:.2f}")
                           + (f" (BIC gap to the best model {k[1] - key[best][1]:.1f})" if k[0] == 0 and key[best][0] == 0 else ""))
            out.append("")
        out += ["| method | fits | runs | reported model is the best model | is a local optimum | local optimum but not the best model | strictly better single edits available (median) | improving path to the best model exists | steepest ascent from it ends at the best model |",
                "|---|---|---|---|---|---|---|---|---|"]
        for m, budgets in PLAN:
            runs = R.load_runs(net, m)
            for b in budgets:
                rows = []
                for s in runs:
                    r = reported(s, b)
                    if r is None:
                        rows.append(None); continue
                    rows.append(fs_of[r["spec_hash"]])
                got = [f for f in rows if f is not None]
                none = len(rows) - len(got)
                is_best = sum(key[f] == key[best] for f in got)
                is_loc = sum(not better[f] for f in got)
                trapped = sum((not better[f]) and key[f] != key[best] for f in got)
                out.append(f"| {R.NAMES[m]} | {b} | {len(rows)}" + (f" ({none} without a model)" if none else "") + f" | {is_best} | {is_loc} | {trapped} | "
                           f"{st.median(len(better[f]) for f in got):.0f} | {sum(reach[f] for f in got)} | {sum(key[steep[f]] == key[best] for f in got)} |")
        out.append("")
    out += ["Note: the baselines' runs with 50 fits may have stopped earlier (stepwise stops by its own rule; hill-climb and random local "
            "search stop when no untried edit is left); the row then describes the model they stopped with. Forge was run with 12 fits.", ""]
    text = "\n".join(out) + "\n"
    (fe.EXP / "analysis" / "local_optimum_oracle.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
