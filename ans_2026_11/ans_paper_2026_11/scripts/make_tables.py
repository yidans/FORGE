#!/usr/bin/env python3
"""Generate every numeric table of the manuscript from the experiment outputs.

  python3 scripts/make_tables.py      (run from ans_paper_2026_11/)

Reads experiments/ans_2026_11/analysis/*.md, *.csv, *.jsonl, development/model_selection_2026-11-12.txt and,
for the network overview only, data/contexts/*.json.  Writes tables/*.tex and tables/SOURCES.md (table ->
source file and line).  Nothing under experiments/ is modified.  No number is typed by hand: the script
copies cells from the source tables and asserts the totals against a second source where one exists.
"""
import csv, json, re, statistics as st
from collections import Counter, OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
EXP = HERE.parent / "experiments" / "ans_2026_11"
A = EXP / "analysis"
OUT = HERE / "tables"
OUT.mkdir(exist_ok=True)
SOURCES = []

NET = OrderedDict([
    ("kapferer", ("Kapferer tailor shop", "work interaction", "D")), ("florentine", ("Florentine families", "marriage", "D")),
    ("krackhardt", ("Krackhardt managers", "advice", "D")), ("glasgow_s50", ("Glasgow s50", "friendship", "D")),
    ("lazega_partners", ("Lazega partners", "collaboration", "Ta")), ("lazega", ("Lazega advice", "advice", "Ta")),
    ("noordin_top", ("Noordin Top", "communication", "Ta")), ("manufacturing_emails", ("Manufacturing e-mail", "e-mail", "Ta")),
    ("enron_emails", ("Enron e-mail", "e-mail", "Ta")), ("faux_mesa", ("Faux Mesa High", "friendship", "Ta")),
    ("faux_dixon", ("Faux Dixon High", "friendship", "Ta")), ("faux_magnolia", ("Faux Magnolia High", "friendship", "Ta")),
    ("faux_desert", ("Faux Desert High", "friendship", "Ta")), ("uk_faculty", ("UK faculty", "friendship", "Ta")),
    ("karate", ("Zachary karate club", "interaction", "T")), ("vdbunt_students", ("van de Bunt students", "friendship", "T")),
    ("chemnet", ("Chemicals policy", "information exchange", "T")), ("swiss_coauthor", ("Swiss political scientists", "co-authorship", "T")),
    ("addhealth_c3", ("Add Health community 3", "friendship", "T")), ("french_blogs", ("French political blogs", "hyperlink", "T")),
    ("mcfarland_c508", ("McFarland classroom 508", "friendship", "T")),
    ("caltech_36", ("Caltech36", "online friendship", "L")), ("email_eu_core", ("Email-Eu-core", "e-mail", "L")),
    ("college_msg", ("CollegeMsg", "private messages", "L")), ("bitcoin_alpha", ("Bitcoin Alpha", "ratings", "L")),
    ("twitch_ru", ("Twitch RU", "online friendship", "L"))])
TEST10 = [k for k, v in NET.items() if v[2] == "Ta"]          # extended set: evaluated at 1 to 50 fits; random revisions; second language model
REFSET = ["lazega_partners", "faux_mesa", "faux_dixon", "faux_magnolia", "faux_desert"]   # networks with a reference model (RQ4, RQ5)
TEST = [k for k, v in NET.items() if v[2] in ("Ta", "T")]     # the 17 test networks
T17 = "test17_summary.md"
B2 = "report_batch2.md"
SET17 = "both batches (17 test networks)"


def actors(k):
    return json.loads((EXP / "data" / "contexts" / f"{k}.json").read_text())["basic"]["nodes"]
METHODS = ["Forge", "stepwise", "hill-climb from null", "random local search", "random", "TPE"]
MNAME = {"Forge": "Forge", "stepwise": "Forward selection", "hill-climb from null": "Hill climbing", "random local search": "Random local search",
         "random": "Random sampling", "TPE": "TPE", "LLM start + random edits": "Forge proposals, random revisions"}


def lines(path):
    return (A / path).read_text().split("\n")


def cells(line):
    return [c.strip() for c in line.replace("\\|", "\x00").strip().strip("|").split("|")]


def table_at(ls, i):
    """Markdown table starting at or after line i -> (first line number (1-based), header, rows)."""
    while not ls[i].startswith("|"):
        i += 1
    start = i
    rows = []
    while i < len(ls) and ls[i].startswith("|"):
        rows.append([c.replace("\x00", "|") for c in cells(ls[i])])
        i += 1
    return start + 1, rows[0], [r for r in rows[2:]]


def find(ls, text, start=0, exact=False):
    for i in range(start, len(ls)):
        if (ls[i].strip() == text) if exact else (text in ls[i]):
            return i
    raise KeyError(text)


def unbold(x):
    return x.replace("**", "").strip()


def src(table, path, line, what=""):
    SOURCES.append(f"| `{table}` | `{path}` | {line} | {what} |")


def write(name, caption, label, colspec, header, body, note=None, size="\\small"):
    tex = ["\\begin{table}[t]", f"\\caption{{{caption}}}\\label{{{label}}}", size, f"\\begin{{tabular}}{{{colspec}}}", "\\toprule",
           " & ".join(header) + " \\\\", "\\midrule"]
    for r in body:
        tex.append(r if isinstance(r, str) else " & ".join(str(c) for c in r) + " \\\\")
    tex += ["\\botrule", "\\end{tabular}"]
    if note:
        tex.append(f"\\footnotetext{{{note}}}")
    tex.append("\\end{table}")
    (OUT / f"{name}.tex").write_text("\n".join(tex) + "\n")


def num(x):
    return x.replace("−", "$-$").replace("-", "$-$") if re.fullmatch(r"[-−][\d.]+", x) else x


# ---------------------------------------------------------------- Table: networks
def t_networks():
    body = []
    groups = [("Development", [k for k, v in NET.items() if v[2] == "D"]), ("Test", sorted(TEST, key=lambda k: (actors(k), TEST.index(k)))),
              ("Large", [k for k, v in NET.items() if v[2] == "L"])]
    use = lambda k, g: "" if g in ("D", "L") else "M, E, R" if k in REFSET else "M, E" if g == "Ta" else "M"
    for gi, (gname, keys) in enumerate(groups):
        if gi:
            body.append("\\midrule")
        body.append(f"\\multicolumn{{8}}{{l}}{{\\emph{{{gname}}}}} \\\\")
        for k in keys:
            name, rel, g = NET[k]
            d = json.loads((EXP / "data" / "contexts" / f"{k}.json").read_text())
            b = d["basic"]
            body.append([name, rel, "yes" if b["directed"] else "no", b["nodes"], b["edges"], f"{b['density']:.3f}", len(d["admissible_terms"]), use(k, g)])
    assert len(TEST) == 17 and len(TEST10) == 10 and all(k in TEST10 for k in REFSET)
    write("tab_networks", "Networks used in the study", "tab:networks", "llcrrrrl",
          ["Network", "Relation", "Directed", "Actors", "Ties", "Density", "Terms", "Analyses"], body,
          "Terms: number of terms in the library of the network. Analyses: M, main comparison after 7 and 12 fits; E, extended set (comparison with up to 50 fits, "
          "random revisions, second language model); R, comparison with a published or generating model and runs with neutral labels. "
          "Sources of the data are given in Additional file 2.", size="\\footnotesize")
    src("tab_networks", "data/contexts/<network>.json", "fields basic, admissible_terms", "one file per network")


# ---------------------------------------------------------------- Table: synthetic recovery by number of fits
def t_synthetic():
    ls = lines("recovery_syntest_budget.md")
    i = find(ls, "## 1. Baselines with 50 fits")
    ln, head, rows = table_at(ls, i)
    d = {(r[0], int(r[1])): r for r in rows}
    body = []
    for m in METHODS:
        row = [MNAME[m]]
        for b in (7, 12, 25, 50):
            row.append(d[(m, b)][3].split("/")[0] if (m, b) in d else "--")
        r12 = d[(m, 12)]
        row += [r12[4], r12[5], r12[6].split("/")[0]]
        body.append(row)
    assert d[("Forge", 12)][3] == "47/60" and d[("stepwise", 50)][3] == "49/60"
    write("tab_synthetic", "Exact recovery of the generating effects on 60 simulated networks", "tab:synthetic", "lrrrrrrr",
          ["Method", "7 fits", "12 fits", "25 fits", "50 fits", "Precision", "Recall", "Unrelated"], body,
          "Networks (of 60, 120 actors, neutral description) whose reported model has exactly the effects of the generating model. "
          "Precision, recall and the number of reported models that contain an attribute unrelated to tie formation refer to 12 fits. Forge was run with 12 fits.")
    src("tab_synthetic", "analysis/recovery_syntest_budget.md", f"{ln}-{ln + len(rows) + 1}", "section 1")


# ---------------------------------------------------------------- Table: description conditions
def t_descriptions():
    ls = lines("recovery_syntest.md")
    i0 = find(ls, "```")
    d = {}
    for j in range(i0 + 2, find(ls, "```", i0 + 1)):
        p = ls[j].split()
        d[(p[0], p[1], int(p[2]))] = (j + 1, p)
    body = []
    for cond, name in (("con", "Consistent"), ("neu", "Neutral"), ("mis", "Misleading")):
        s1, f12 = d[("forge3:stage1", cond, 1)][1], d[("forge3", cond, 12)][1]
        body.append([name, s1[4].split("/")[0], s1[5], s1[7].split("/")[0], f12[4].split("/")[0], f12[5], f12[7].split("/")[0]])
    write("tab_descriptions", "Recovery under three kinds of description", "tab:descriptions", "lrrrrrr",
          ["Description", "Exact", "Precision", "Unrelated", "Exact", "Precision", "Unrelated"], body,
          "Columns 2 to 4: first proposal of Stage I. Columns 5 to 7: reported model after 12 fits. Exact and Unrelated are counts of 60 networks; "
          "Unrelated counts models that contain an attribute unrelated to tie formation.")
    src("tab_descriptions", "analysis/recovery_syntest.md", f"{d[('forge3','con',12)][0]}-{d[('forge3:stage1','neu',1)][0]}", "first code block")


# ---------------------------------------------------------------- Table: real networks, 12 fits
def t_real():
    ls = lines(B2)
    i = find(ls, f"### (B) Adequacy-then-BIC order, mean rank, 12 fits \u2014 {SET17} \u2014 S_eval-L", exact=True)
    end = find(ls, "### ", i + 1)
    data, blocks, first = {}, [], None
    j = i
    while j < end:
        if ls[j].startswith("| network |"):
            ln, head, rows = table_at(ls, j)
            first = first or ln
            blocks.append([r[0] for r in rows])
            for r in rows:
                data[r[0]] = [re.search(r"(\d+)/(\d+).*\[([\d.]+)\]", c).groups() for c in r[1:]]
            j += len(rows) + 2
        j += 1
    scored, unscored = blocks
    assert sorted(scored + unscored) == sorted(TEST) and len(scored) == 12
    lc, _, crow = table_at(ls, find(ls, "| Forge vs |", i))
    assert all(r[1] == "12" for r in crow)
    mr_scored = [crow[0][3]] + [r[4] for r in crow]
    ia = find(ls, f"### The same order scored on every network of the set \u2014 {SET17} \u2014 S_eval-L", exact=True)
    la, _, arow = table_at(ls, ia)
    a12 = [r for r in arow if r[0] == "12"]
    mr_all = [a12[0][3]] + [r[4] for r in a12]
    body, tot = [], [0] * 6
    for bi, block in enumerate((scored, unscored)):
        if bi:
            body.append("\\midrule")
        for k in sorted(block, key=lambda k: (actors(k), TEST.index(k))):
            row = [NET[k][0]]
            for c, (a, n, rk) in enumerate(data[k]):
                assert n == "5"
                row.append(f"{a} ({rk})")
                tot[c] += int(a)
            body.append(row)
    assert tot == [39, 13, 10, 21, 24, 25], tot
    l17 = lines(T17)
    k17 = [n for n, l in enumerate(l17) if l.startswith("| **all 17** |")][1]
    assert [unbold(c).split("/")[0] for c in cells(l17[k17])[1:7]] == [str(t) for t in tot]
    body.append("\\midrule")
    body.append(["Adequate, of 85"] + tot)
    body.append(["Mean rank, first 12 networks"] + mr_scored)
    body.append(["Mean rank, all 17 networks"] + mr_all)
    write("tab_real", "Reported models after 12 fits on the 17 test networks", "tab:real", "lrrrrrr",
          ["Network"] + [MNAME[m].replace("Forward selection", "Forward sel.").replace("Random local search", "Local search").replace("Random sampling", "Random")
                         .replace("Hill climbing", "Hill climb.") for m in METHODS], body,
          "Cell: runs (of 5) whose reported model is adequate. In brackets, the mean rank of the method's runs among the 30 runs on that network "
          "(1 = best) under the ranking rule of Section~\\ref{sec:problem}. The first 12 networks are those on which some method reported an adequate model; "
          "the main comparison of mean ranks uses these. Networks are ordered by number of actors within each block.", size="\\footnotesize")
    src("tab_real", f"analysis/{B2}", f"{first}-{end}; {lc}-{lc + 6}; {la}-{la + 11}", "17 networks, 12 fits: cells; mean ranks (scored networks); mean ranks (all 17)")
    src("tab_real", f"analysis/{T17}", f"{k17 + 1}", "check of the totals")
    # budgets
    lb = lines("budget_evidence.md")
    it = find(lb, "| **total** |")
    t = [unbold(c) for c in cells(lb[it])][1:]
    assert t[0] == "21/50"
    k = find(lb, "Fits a baseline needs to reach Forge's number of adequate runs (Forge: 19/50 at 7 fits, 21/50 at 12 fits)")
    ln, head, rows = table_at(lb, k)
    need = {r[0]: r[2] for r in rows}
    body = []
    for c, m in enumerate(METHODS[1:]):
        v = t[1 + 3 * c: 4 + 3 * c]
        n = need[m]
        body.append([MNAME[m]] + [x.split("/")[0] for x in v] + [re.match(r"\d+", n).group(0) if n[0].isdigit() else "not reached"])
    write("tab_budget", "Adequate reported models on the extended set when the other methods receive more fits", "tab:budget", "lrrrr",
          ["Method", "12 fits", "25 fits", "50 fits", "Fits to reach 21"], body,
          "Runs (of 50) on the extended set of ten test networks (Table~\\ref{tab:networks} of the article) whose reported model is adequate. Forge on the same networks: "
          "21 of 50 after 12 fits. Last column: number of fits at which the method first reaches 21 adequate runs, within 50 fits.")
    src("tab_budget", "analysis/budget_evidence.md", f"{it + 1}; {ln}-{ln + len(rows) + 1}", "total row; fits needed (test networks)")


# ---------------------------------------------------------------- Table: where the gain comes from
def t_ablation():
    ls = lines("recovery_syntest_budget.md")
    i = find(ls, "## 3. Ablation")
    ln, head, rows = table_at(ls, i)
    d = {(r[0], int(r[1])): r for r in rows}
    names = [("Forge (LLM start + LLM edits)", "Forge"), ("LLM start + random edits", "Forge proposals, random revisions"),
             ("random local search (random start + random edits)", "Random proposals, random revisions")]
    la = lines("ablation_llm_rand_real.md")
    alls = [(k + 1, [unbold(c) for c in cells(l)]) for k, l in enumerate(la) if l.startswith("| **all** |")][:2]
    (l7, a7), (l12, a12) = alls
    assert a12[2] == "21/50" and a12[5] == "21/50"
    real = {"Forge": (a7[2], a12[2]), "Forge proposals, random revisions": (a7[5], a12[5])}
    body = []
    for key, name in names:
        r7, r12 = d[(key, 7)], d[(key, 12)]
        body.append([name, r7[3].split("/")[0], r12[3].split("/")[0], r12[6].split("/")[0]]
                    + ([real[name][0].split("/")[0], real[name][1].split("/")[0]] if name in real else ["--", "--"]))
    write("tab_ablation", "Proposals and revisions: what each contributes", "tab:ablation", "lrrrrr",
          ["Variant", "7 fits", "12 fits", "Unrelated", "7 fits", "12 fits"], body,
          "Columns 2 to 4: simulated networks (of 60), exact recovery after 7 and 12 fits and reported models after 12 fits that contain an unrelated attribute. "
          "Columns 5 and 6: the extended set of ten test networks, runs (of 50) whose reported model is adequate. The third variant was run on the empirical "
          f"networks as the random local search of Table~\\ref{{tab:real}}. BIC where both variants report an adequate model after 12 fits: {a12[9]} paired runs, "
          f"median difference {num(a12[10])} (Forge minus random revisions), Forge lower in {a12[11].split('/')[0].strip()}.")
    src("tab_ablation", "analysis/recovery_syntest_budget.md", f"{ln}-{ln + len(rows) + 1}", "section 3")
    src("tab_ablation", "analysis/ablation_llm_rand_real.md", f"{l7}; {l12}", "rows 'all', test networks, 7 and 12 fits")


# ---------------------------------------------------------------- Table: mechanism overlap and anonymized inputs
def t_overlap():
    l4 = lines("rq4_mechanisms.md")
    i = find(l4, "**Level 1**")
    ln4, head, rows = table_at(l4, i)
    j4 = {r[0]: dict(zip(head[1:], [c.split(" ")[0] for c in r[1:]])) for r in rows}
    out, srcs = {}, []
    for tag, path in (("new", "rq5_anonymized.md"), ("orig", "rq5_anonymized_origseeds.md")):
        l5 = lines(path)
        i = find(l5, "**Level 1** (primary)")
        ln, head, rows = table_at(l5, i)
        jac = {r[0]: (r[1].split(" ")[0], r[2].split(" ")[0]) for r in rows}
        ad = [[unbold(c) for c in cells(l)] for l in l5 if l.startswith("| **all five: adequate")]
        out[tag] = (jac, ad[1][2].split(" ")[0], ad[1][1].split(" ")[0], {h: c.split(" ")[0] for h, c in zip(METHODS[1:], ad[1][3:])})
        srcs.append((path, ln))
    jo = out["orig"][0]
    assert jo["12"][0] == j4["12"]["Forge"] == "0.46"
    body = [["Forge", jo["first candidate"][0], j4["7"]["Forge"], j4["12"]["Forge"], out["orig"][2].split("/")[0]],
            ["Forge, neutral labels, original seeds", jo["first candidate"][1], jo["7"][1], jo["12"][1], out["orig"][1].split("/")[0]],
            ["Forge, neutral labels, new seeds", out["new"][0]["first candidate"][1], out["new"][0]["7"][1], out["new"][0]["12"][1], out["new"][1].split("/")[0]],
            "\\midrule"]
    for m in METHODS[1:]:
        body.append([MNAME[m], "--", j4["7"][m], j4["12"][m], out["orig"][3][m].split("/")[0]])
    write("tab_overlap", "Agreement with published or generating models on five networks", "tab:overlap", "lrrrr",
          ["Method", "First proposal", "7 fits", "12 fits", "Adequate"], body,
          "Columns 2 to 4: mean Jaccard index between the mechanisms of the model and those of the reference, over five networks. "
          "Adequate: reported models after 12 fits that are adequate, of 25 runs.")
    src("tab_overlap", "analysis/rq4_mechanisms.md", f"{ln4}-{ln4 + 3}", "summary, level 1")
    for path, ln in srcs:
        src("tab_overlap", f"analysis/{path}", f"{ln}-{ln + 4}; rows 'all five'", "summary level 1; adequate at 12 fits")


# ---------------------------------------------------------------- Table: time and cost
def t_cost():
    l17 = lines(T17)
    i = find(l17, "## 6. Forge: LLM calls, waiting time and cost per run")
    ln, head, rows = table_at(l17, i)
    names = {"17 test networks": "Test networks (17)", "4 development networks": "Development networks (4)", "5 large networks": "Large networks (5)"}
    body = []
    for r in rows:
        name = unbold(r[0]).split(",")[0]
        if name in names:
            body.append([names[name], r[1], r[2], r[3], r[4], r[5], r[6], r[8]])
    assert len(body) == 3
    ls = lines("budget_evidence.md")
    k = find(ls, "Forge, mean per run:")
    m = re.search(r"([\d.]+) fits, ([\d.]+) s fitting .*?, ([\d.]+) LLM calls, ([\d.]+) s waiting for the LLM, ([\d.]+) s in total \((\d+)% LLM\), LLM cost ([\d.]+) USD", ls[k])
    body.append(["Simulated networks (60)", "60", m.group(1), m.group(3), m.group(4), m.group(7), m.group(2), m.group(6) + "%"])
    body = [[c.replace("%", "\\%") if isinstance(c, str) else c for c in r] for r in body]
    write("tab_cost", "Language-model calls, time and cost of one Forge run", "tab:cost", "lrrrrrrr",
          ["Networks", "Runs", "Fits", "Calls", "Waiting (s)", "Cost (USD)", "Fitting (s)", "Share waiting"], body,
          "Means per run. Waiting: time spent waiting for the language model. Share waiting: waiting time as a share of the run. "
          "Runs on the large networks had 7 fits, and two development networks had 15.", size="\\footnotesize")
    src("tab_cost", f"analysis/{T17}", f"{ln}-{ln + len(rows) + 1}", "section 6")
    src("tab_cost", "analysis/budget_evidence.md", f"{k + 1}", "simulated networks")


# ---------------------------------------------------------------- Table: large networks
def t_large():
    ls = lines("report_main.md")
    i = find(ls, "### (B) Adequacy-then-BIC order, mean rank, 7 fits — large networks — S_eval-L", exact=True)
    ln, head, rows = table_at(ls, find(ls, "| network |", i))
    body = []
    for r in rows:
        row = [NET[r[0]][0]]
        for c in r[1:]:
            m = re.search(r"max\|z\| ([\d.]+)", c)
            row.append(f"{float(m.group(1)):.0f}" if m else "no usable model")
        body.append(row)
    write("tab_large", "Largest standardized residual of the reported models on the large networks", "tab:large", "lrrr",
          ["Network", "Forge", "Random sampling", "TPE"], body,
          "Median over three runs of the largest absolute standardized goodness-of-fit residual of the reported model after 7 fits. "
          "No reported model on these networks is adequate.")
    src("tab_large", "analysis/report_main.md", f"{ln}-{ln + len(rows) + 1}", "large networks, 7 fits")


# ---------------------------------------------------------------- Table: sensitivity
def t_sensitivity():
    ls = lines(T17)
    i = find(ls, "### 3a. Networks where some method reaches an adequate model")
    ln, head, rows = table_at(ls, i)
    body = []
    for r in rows:
        if r[0] != "12":
            continue
        base = [float(c.split(" ")[0]) for c in r[5:10]]
        wins = min(int(re.search(r"\((\d+)/", c).group(1)) for c in r[5:10])
        assert r[12] == "yes"
        body.append([r[1].replace(" [main]", ""), r[2], r[3], r[4], f"{min(base):.2f}--{max(base):.2f}", f"{wins}/{r[3]}"])
    assert len(body) == 12 and body[0][2:4] == ["12", "5.53"]
    # PBIC in place of BIC (analysis/pbic_summary.md, section 2; computed 2026-11-26, post hoc use)
    pl = lines("pbic_summary.md")
    pln, _, prows = table_at(pl, find(pl, "## 2. Order of the main table with PBIC in place of BIC"))
    pb = [r for r in prows if r[0] == "12" and r[1] == "PBIC"]
    assert [r[2] for r in pb] == ["0.05", "0.01", "0.10"]
    for r, ref in zip(pb, body[:3]):
        assert r[3] == ref[2]                      # same scored networks as the BIC row with that threshold
        base = [float(c.split(" ")[0]) for c in r[5:10]]
        wins = min(int(re.search(r"\((\d+)/", c).group(1)) for c in r[5:10])
        assert float(r[4]) < min(base)
        body.append(["PBIC", r[2], r[3], r[4], f"{min(base):.2f}--{max(base):.2f}", f"{wins}/{r[3]}"])
    k = find(ls, "| 12 | 15% | some method adequate |")
    r = cells(ls[k])
    base = [float(c.split(" ")[0]) for c in r[5:10]]
    wins = min(int(re.search(r"\((\d+)/", c).group(1)) for c in r[5:10])
    body.append("\\midrule")
    body.append(["log(dyads), density tolerance 15\\%", "0.05", r[3], r[4], f"{min(base):.2f}--{max(base):.2f}", f"{wins}/{r[3]}"])
    write("tab_sensitivity", "Mean rank after 12 fits under other scoring choices", "tab:sensitivity", "lrrrrr",
          ["BIC penalty", "$\\alpha$", "Networks", "Forge", "Other methods", "Forge better"], body,
          "Networks: test networks (of 17) on which some method reports an adequate model under that choice. Other methods: range of the five mean ranks. "
          "Forge better: smallest number of networks, over the five other methods, on which Forge has the better mean rank. "
          "PBIC: BIC of the maximum pseudo-likelihood fit, with the penalty log(dyads). "
          "The first row is the main setting. The searches used the main setting, and only the final scoring changes.")
    src("tab_sensitivity", f"analysis/{T17}", f"{ln}-{ln + len(rows) + 1}; {k + 1}", "section 3a, rows with b = 12; section 4, 12 fits, 15%")
    src("tab_sensitivity", "analysis/pbic_summary.md", f"{pln}-{pln + len(prows) + 1}", "section 2, rows with 12 fits and PBIC, scored networks")


# ---------------------------------------------------------------- Table: choice of the language model
def t_llm():
    path = A / "development" / "model_selection_2026-11-12.txt"
    name = {"gpt54": "GPT-5.4", "sonnet55": "Claude Sonnet 5.5", "gpt61sol": "GPT-6.1 Sol", "gpt61terra": "GPT-6.1 Terra"}
    body, rowsrc = [], []
    for k, l in enumerate(path.read_text().split("\n")):
        p = l.split()
        if p and p[0] in name:
            f = [x for x in re.split(r"\s*\|\s*", l)]
            syn, real, tail = f[1].split(), f[2].split(), f[3].split()
            body.append((list(name).index(p[0]), [name[p[0]], syn[0].split("/")[0], syn[-1].split("/")[0], real[0].split("/")[0], tail[1], tail[2].replace("$", "")]))
            rowsrc.append(k + 1)
    body = [b for _, b in sorted(body)]
    write("tab_llm", "Language models compared on the development data", "tab:llm", "lrrrrr",
          ["Language model", "Exact, 7 fits", "Unrelated", "Adequate, 7 fits", "Unusable replies", "Cost (USD)"], body,
          "Exact: simulated development networks (of 30 runs) recovered exactly after 7 fits. Unrelated: reported models after 12 fits with an unrelated attribute. "
          "Adequate: runs (of 6) on two empirical development networks with an adequate model after 7 fits. Unusable replies: replies that could not be used, of all replies. Cost: total for 36 runs.")
    src("tab_llm", "analysis/development/model_selection_2026-11-12.txt", f"{min(rowsrc)}-{max(rowsrc)}", "one row per model")


# ---------------------------------------------------------------- Table: case study
def t_case():
    def label(c):
        m = re.fullmatch(r"nodematch\.(\w+)\.(\d+)", c)
        if m:
            return f"Same {m.group(1).lower()}, category {m.group(2)}"
        m = re.fullmatch(r"nodefactor\.(\w+)\.(\d+)", c)
        if m:
            return f"{m.group(1)} category {m.group(2)}, main effect"
        m = re.fullmatch(r"nodematch\.(\w+)", c)
        if m:
            return f"Same {m.group(1).lower()}"
        return c.replace("gwesp.fixed.", "Shared partners (GWESP), decay ").replace("edges", "Edges")
    rows = [r for r in csv.DictReader(open(A / "coefficients_final_models.csv")) if r["network"] == "lazega_partners" and r["fits"] == "12"]
    def modal(method):
        cnt = Counter(h for h in {(r["run"], r["spec_hash"]) for r in rows if r["method"] == method} for h in [h[1]])
        h, n = cnt.most_common(1)[0]
        coefs = OrderedDict()
        for r in rows:
            if r["method"] == method and r["spec_hash"] == h and r["coefficient"] not in coefs:
                coefs[r["coefficient"]] = (float(r["estimate_s1"]), float(r["se_s1"]), float(r["bic"]), r["adequate"])
        return h, n, coefs
    hf, nf, cf = modal("forge3")
    hs, ns, cs = modal("stepwise")
    pub = None
    for l in open(A / "reeval_long_refs_s1.jsonl"):
        r = json.loads(l)
        if r["network"] == "lazega_partners":
            pub = r
    pub2 = [json.loads(l) for l in open(A / "reeval_long_refs_s2.jsonl") if json.loads(l)["network"] == "lazega_partners"][0]
    cp = OrderedDict((k, (v, pub["standard_errors"][k])) for k, v in pub["coefficients"].items())
    order = list(cp) + [k for k in cf if k not in cp] + [k for k in cs if k not in cp and k not in cf]
    f = lambda d, k: f"{d[k][0]:.2f} ({d[k][1]:.2f})".replace("-", "$-$") if k in d else ""
    body = [[label(k), f(cp, k), f(cf, k), f(cs, k)] for k in order]
    body.append("\\midrule")
    body.append(["BIC", f"{max(pub['bic'], pub2['bic']):.1f}", f"{list(cf.values())[0][2]:.1f}", f"{list(cs.values())[0][2]:.1f}"])
    body.append(["Runs reporting this model", "", f"{nf} of 5", f"{ns} of 5"])
    write("tab_case", "Three models for the Lazega partners network", "tab:case", "lrrr",
          ["Term", "Published", "Forge", "Forward selection"], body,
          "Estimates with standard errors in brackets, from the first set of evaluation seeds. All three models are adequate. Forge and forward selection: "
          "the model reported most often after 12 fits. BIC: the larger of the two values from the two sets of seeds.")
    src("tab_case", "analysis/coefficients_final_models.csv", f"network lazega_partners, fits 12, spec {hf} (Forge), {hs} (stepwise)", "estimate_s1, se_s1, bic")
    src("tab_case", "analysis/reeval_long_refs_s1.jsonl, _s2.jsonl", "network lazega_partners", "published specification")


# ---------------------------------------------------------------- Table: second language model
def t_sonnet():
    ls = lines("report_sonnet55.md")
    i = find(ls, "## (i) Synthetic test set")
    ln1, h1, r1 = table_at(ls, i)
    ln2, h2, r2 = table_at(ls, ln1 + len(r1) + 2)
    ex = {r[0]: (r[1].split("/")[0], r[2].split("/")[0]) for r in r1}
    un = {(r[0], r[1]): r[4].split("/")[0] for r in r2}
    pr = {(r[0], r[1]): r[2] for r in r2}
    k7 = find(ls, "Adequate reported models at 7 fits:")
    k12 = find(ls, "Adequate reported models at 12 fits:")
    ad = {}
    for b, k in ((7, k7), (12, k12)):
        m = re.search(r"GPT-5.4 (\d+)/(\d+); Sonnet 5.5 (\d+)/(\d+)", ls[k])
        assert m.group(2) == m.group(4) == "30"
        ad[b] = (m.group(1), m.group(3))
    rk = {}
    for name in ("GPT-5.4", "Sonnet 5.5"):
        j = find(ls, f"### (B) Adequacy-then-BIC order, mean rank, 12 fits \u2014 Forge with {name}, runs 1\u20133 \u2014 S_eval-L", exact=True)
        lc, _, crow = table_at(ls, find(ls, "| Forge vs |", j))
        rk[name] = (crow[0][3], min(float(r[4]) for r in crow), max(float(r[4]) for r in crow), min(int(r[2].split("/")[0]) for r in crow), crow[0][1], lc)
    body = []
    for col, name in ((0, "GPT-5.4"), (1, "Sonnet 5.5")):
        body.append([{"GPT-5.4": "GPT-5.4 (main results)", "Sonnet 5.5": "Claude Sonnet 5.5"}[name], ex["Stage I, first candidate"][col], ex["reported model, 7 fits"][col],
                     ex["reported model, 12 fits"][col], un[("reported model, 12 fits", name)], ad[7][col], ad[12][col], rk[name][0], f"{rk[name][1]:.2f}--{rk[name][2]:.2f}"])
    assert body[0][3] == "47" and body[0][1] == "4"
    write("tab_sonnet", "Forge with a second language model", "tab:sonnet", "lrrrrrrrr",
          ["Language model", "First", "7 fits", "12 fits", "Unrelated", "7 fits", "12 fits", "Forge", "Others"], body,
          "Columns 2 to 5: simulated networks (of 60), exact recovery by the first Stage I proposal and by the reported model after 7 and 12 fits, and reported models after 12 fits "
          "with an unrelated attribute. Columns 6 and 7: runs (of 30, three per network on the extended set) whose reported model is adequate. Columns 8 and 9: mean rank after 12 fits "
          f"on the {rk['GPT-5.4'][4]} networks of the extended set where some method reported an adequate model, for Forge and for the five other methods (range). "
          "Prompts, workflow and numbers of fits are identical for the two language models.", size="\\footnotesize")
    src("tab_sonnet", "analysis/report_sonnet55.md", f"{ln1}-{ln1 + len(r1) + 1}; {ln2}-{ln2 + len(r2) + 1}; {k7 + 1}; {k12 + 1}; {rk['GPT-5.4'][5]}-{rk['GPT-5.4'][5] + 6}; {rk['Sonnet 5.5'][5]}-{rk['Sonnet 5.5'][5] + 6}",
        "synthetic recovery; adequate runs; mean ranks at 12 fits")


if __name__ == "__main__":
    for fn in (t_networks, t_synthetic, t_descriptions, t_real, t_ablation, t_overlap, t_cost, t_large, t_sensitivity, t_llm, t_case, t_sonnet):
        fn()
    (OUT / "SOURCES.md").write_text("# Sources of the generated tables\n\nPaths are relative to `experiments/ans_2026_11/`. Line numbers refer to the files as they were when `scripts/make_tables.py` last ran.\n\n"
                                    "| table | source file | lines | part |\n|---|---|---|---|\n" + "\n".join(SOURCES) + "\n")
    print("\n".join(SOURCES))
