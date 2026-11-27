#!/usr/bin/env python3
"""Second batch of test networks (PROTOCOL change log 2026-11-17): the same statistics as the first batch,
reported three ways: first batch as it stands, second batch alone, both batches together.

  report_batch2.py [--sets first,second,both] [--out analysis/report_batch2.md]

Nothing is redefined here: every table is produced by the Report class of report.py (main table of PROTOCOL 8a,
the appendix tables, the strict-convergence line), and the "scored on all networks" table repeats section 4 of
posthoc_checks.py. Only the list of networks changes. Written on 2026-11-17 before any second-batch run had
started, and checked by reproducing the first-batch tables of report_main.md and posthoc_checks.md.
"""
from __future__ import annotations

import argparse
import json
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import report as R  # noqa: E402

BATCH2 = json.loads((fe.EXP / "data" / "batch2_networks.json").read_text())["networks"]
METHODS = [R.FORGE] + R.BASELINES
SETS = {"first": ("first batch (10 test networks, unchanged)", R.TEST),
        "second": (f"second batch ({len(BATCH2)} test networks)", BATCH2),
        "both": (f"both batches ({len(R.TEST) + len(BATCH2)} test networks)", R.TEST + BATCH2)}


def all_scored(nets, source="long"):
    """The adequacy-then-BIC order scored on every network of the set (posthoc_checks.py, section 4)."""
    out = ["| b | Forge vs | Forge better / equal / worse | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |",
           "|---|---|---|---|---|---|---|"]
    for b in (7, 12):
        rep = R.Report(source)
        rk = [rep.ranks(net, b, METHODS)[0] for net in nets]
        ps = [R.wilcoxon([r[m] - r[R.FORGE] for r in rk]) for m in R.BASELINES]
        for m, p, ph in zip(R.BASELINES, ps, R.holm(ps)):
            d = [r[m] - r[R.FORGE] for r in rk]
            out.append(f"| {b} | {R.NAMES[m]} | {sum(x > 0 for x in d)} / {sum(x == 0 for x in d)} / {sum(x < 0 for x in d)} | "
                       f"{st.mean(r[R.FORGE] for r in rk):.2f} | {st.mean(r[m] for r in rk):.2f} | {p:.3f} | {ph:.3f} |")
        if rep.missing_keys:
            out.append(f"| {b} | | {len(rep.missing_keys)} models not finished under {rep.source_tag()}, counted as unusable | | | | |")
    return out + [""]


def tables(source, parts, nets, label):
    rep = R.Report(source)
    for b in (7, 12):
        if "A" in parts:
            rep.section_a(nets, b, label)
        if "B" in parts:
            rep.section_b(nets, b, label)
    rep.strict_convergence(nets)
    if rep.missing:
        rep.say(f"WARNING: {len(rep.missing_keys)} models have no complete {rep.source_tag()} record yet and were treated as missing "
                f"(networks: {', '.join(sorted({n for n, _ in rep.missing_keys}))}). Tables above are incomplete for these networks.")
        rep.say()
    return rep.lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sets", default="first,second,both")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    lines = [f"# Test networks in two batches (protocol {R.P})", "",
             "The second batch was added on 2026-11-17, after the results of the first batch had been seen. Its selection rules were "
             "written down before the search for networks and amended once, after the list of candidates but before any data were "
             "downloaded and before anything was run (PROTOCOL change log 2026-11-17). Forge, the baselines, the budgets, the evaluation "
             "and the statistics are those of the first batch. The first-batch tables are the ones in report_main.md; only the "
             "second batch alone is free of the decision to add networks after seeing results.", "",
             "Second batch: " + ", ".join(BATCH2) + ".", ""]
    for key in a.sets.split(","):
        label, nets = SETS[key]
        lines += [f"## {label}", "", "### Main table: adequacy-then-BIC mean rank under S_eval-L (PROTOCOL 8a)", ""]
        lines += tables("long", "B", nets, label)
        lines += [f"### The same order scored on every network of the set — {label} — S_eval-L", ""] + all_scored(nets)
        lines += ["### Appendix: the same table under the original S_eval", ""] + tables("seval", "B", nets, label)
        lines += ["### Appendix: median best-q (PROTOCOL 8 as written) under the original S_eval", ""] + tables("seval", "A", nets, label)
        lines += ["### Appendix: median best-q under S_eval-L", ""] + tables("long", "A", nets, label)
    text = "\n".join(lines) + "\n"
    if a.out:
        (fe.EXP / a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
