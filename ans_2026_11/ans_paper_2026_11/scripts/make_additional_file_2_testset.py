#!/usr/bin/env python3
"""Additional file 2, section S1: how the test set was assembled, and the main comparison for each of its parts.

  python3 scripts/make_additional_file_2_testset.py      (run from ans_paper_2026_11/)

The tables are copied from experiments/ans_2026_11/analysis/report_batch2.md (no number is typed by hand); the
text states what the PROTOCOL change log of 2026-11-17 records.  Writes additional/additional_file_2_S1_test_set.md.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SRC = HERE.parent / "experiments" / "ans_2026_11" / "analysis" / "report_batch2.md"
ls = SRC.read_text().split("\n")
SETS = [("first batch (10 test networks, unchanged)", "Ten networks of the first test runs"),
        ("second batch (7 test networks)", "Seven networks added on 17 November 2026"),
        ("both batches (17 test networks)", "All 17 networks (as in the main text)")]
NAMES = {"stepwise": "Forward selection", "hill-climb from null": "Hill climbing", "random local search": "Random local search",
         "random": "Random sampling", "TPE": "TPE"}


def find(text, start=0):
    for i in range(start, len(ls)):
        if ls[i].strip() == text:
            return i
    raise KeyError(text)


def table(i):
    while not ls[i].startswith("|"):
        i += 1
    j = i
    while j < len(ls) and ls[j].startswith("|"):
        j += 1
    return i + 1, ls[i:j]


def rename(rows):
    out = []
    for r in rows:
        c = [x.strip() for x in r.strip().strip("|").split("|")]
        for k, x in enumerate(c):
            if x in NAMES:
                c[k] = NAMES[x]
        out.append("| " + " | ".join(c) + " |")
    return out


out = ["# Additional file 2, Section S1. Composition of the test set", "",
       "The test set has 17 networks (Table 1 of the main text). Ten of them formed the test set on which the frozen workflow and the comparison "
       "methods were first run; they are the networks marked in Table 1, on which reported models were evaluated at every number of fits. Seven were added on "
       "17 November 2026, when the results on the first ten were available, to enlarge the empirical comparison. Forge, the comparison methods, "
       "the numbers of fits, the evaluation and the statistics were the same for all 17 networks and were not changed.", "",
       "The seven networks were selected by a written rule. The rule was fixed before the search for networks and amended once, after the list of "
       "candidates had been seen and before any data were opened or any method was run. Every data object of a closed list of 24 R packages for "
       "network analysis was judged against six criteria, and all objects that met them were included: (1) the nodes are people, organizations, or "
       "blogs, accounts or pages run by them, and the ties are an observed positive relation; (2) between 30 and 2000 nodes; (3) at least one "
       "categorical node attribute distributed with the data; (4) not used at any earlier stage of the project, and not from the same school, group or "
       "data as a network already used; (5) one network per original study; (6) reducible to one binary network by fixed rules. Density, clustering, "
       "ease of estimation and the existence of a published ERGM were not criteria. The amendment admitted blogs and pages as nodes, fixed the coding "
       "of graded relations, and took the last instead of the first time point of panel data. The full record, with every object judged and the "
       "reason for each exclusion, is in the repository (PROTOCOL change log of 2026-11-17 and `analysis/batch2_candidates_2026-11-17.md`).", "",
       "The main text reports the 17 networks together. The tables below give the main comparison for the ten networks, for the seven networks and "
       "for all 17. The comparison on the seven added networks alone is the one that does not depend on the decision to add networks after results "
       "had been seen; with six scored networks, the smallest Holm-adjusted p-value it can give is 0.156.", ""]
sources = []
for key, title in SETS:
    out += [f"## {title}", ""]
    for b in (12, 7):
        i = find(f"### (B) Adequacy-then-BIC order, mean rank, {b} fits — {key} — S_eval-L")
        ln, rows = table(next(k for k in range(i, len(ls)) if ls[k].startswith("| Forge vs |")))
        out += [f"Mean rank after {b} fits, networks on which some method reports an adequate model (final evaluation):", ""] + rename(rows) + [""]
        sources.append((title, f"main comparison, {b} fits", ln, ln + len(rows) - 1))
    i = find(f"### The same order scored on every network of the set — {key} — S_eval-L")
    ln, rows = table(i)
    out += ["Mean rank scored on every network of the set (b = number of fits):", ""] + rename(rows) + [""]
    sources.append((title, "all networks scored", ln, ln + len(rows) - 1))
    for b in (12, 7):
        i = find(f"### (A) Median best-q (PROTOCOL 8 as written), {b} fits — {key} — S_eval-L")
        ln, rows = table(next(k for k in range(i, len(ls)) if ls[k].startswith("| Forge vs |")))
        out += [f"Median discrepancy after {b} fits, the comparison fixed before the test runs (final evaluation):", ""] + rename(rows) + [""]
        sources.append((title, f"median discrepancy, {b} fits", ln, ln + len(rows) - 1))
out += ["## Sources", "", "All tables: `experiments/ans_2026_11/analysis/report_batch2.md`.", "", "| part | table | lines |", "|---|---|---|"]
out += [f"| {t} | {w} | {a}-{b} |" for t, w, a, b in sources]
(HERE / "additional" / "additional_file_2_S1_test_set.md").write_text("\n".join(out) + "\n")
print("\n".join(out[:60]))
