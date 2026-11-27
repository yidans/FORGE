"""Tables for Stage IV (v3, the frozen version), from stored records only.
  tab_interp.tex   : Stage IV output (both layers) for Lazega partners run 1 and Noordin Top run 1 (figures/data/*_run1_stage4v3.json)
  tab_readings.tex : verbatim technical sentences on terms that are easy to misread, independent set, GPT-5.4
                     (experiments/ans_2026_11/analysis/stage4v3_val_sentences_for_judges.csv)
  tab_stage4.tex   : scores (experiments/ans_2026_11/analysis/report_stage4_final.md, section 2 and PROTOCOL 2026-11-25 00:07)"""
import csv, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]; EXP = ROOT.parent / "experiments/ans_2026_11"
def esc(t):
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$"), ("|", r"$|$")]:
        t = t.replace(a, b)
    return t
def tt(term): return r"\texttt{" + esc(term).replace("(", "(\\allowbreak ", 1).replace(", ", ",\\allowbreak{} ") + "}"
LAB = {"closure": "Closure", "homophily": "Homophily", "actor_attribute": "Attribute", "reciprocity": "Reciprocity",
       "degree": "Degree", "two_path": "Two-path", "dyadic_covariate": "Dyadic covariate"}

# ---------------- Table: Stage IV output for two models (v3, both layers)
def panel(fname, title, est, lim_key=None):
    p = json.load(open(ROOT / "figures/data" / fname))["parsed"]
    terms = [t["term"] for t in p["term_interpretations"]]
    rows = [r"\multicolumn{4}{l}{\emph{" + title + r"}} \\"]
    for t in p["term_interpretations"]:
        s = esc(t["interpretation"])
        for term in sorted(terms, key=len, reverse=True): s = s.replace(esc(term), r"\texttt{" + esc(term) + "}")
        rows.append(tt(t["term"]) + " & " + est[t["term"]] + " & " + ", ".join(LAB[l] for l in t["mechanism_labels"]) + " & " + s + r" \\")
    rows.append(r"\multicolumn{4}{p{0.94\textwidth}}{\emph{Plain-language summary.} " + esc(p["plain_summary"]) + r"} \\")
    if lim_key:
        lims = [x for x in p["limitations"] if lim_key in x]; assert len(lims) == 1
        rows.append(r"\multicolumn{4}{p{0.94\textwidth}}{\emph{Stated limitation (one of " + str(len(p["limitations"])) + r").} " + esc(lims[0]) + r"} \\")
    return rows
la = panel("lazega_partners_run1_stage4v3.json", "(a) Lazega partners: collaboration among 36 partners of a law firm; adequate model",
           {"gwesp(decay=0.5, fixed=TRUE)": "1.51", 'nodematch("Office")': "1.29", 'nodefactor("Office")': "0.28, 1.29", 'nodematch("Practice")': "0.68"},
           lim_key="only one actor")
no = panel("noordin_top_run1_stage4v3.json", "(b) Noordin Top: communication and coordination among 79 members of a covert organization; adequate model",
           {"gwesp(decay=0.5, fixed=TRUE)": "1.92", "gwdegree(decay=0.5, fixed=TRUE)": "1.29", 'nodematch("group")': "0.45", 'nodematch("noordin")': "0.77"})
HEAD = [r"\footnotesize", r"\begin{tabular}{p{0.24\textwidth}p{0.07\textwidth}p{0.1\textwidth}p{0.45\textwidth}}", r"\toprule",
        r"Term & Estimate & Formation process & Technical interpretation \\", r"\midrule"]
# the two panels do not fit on one page: panel (a) in the first float, panel (b) in a continuation with the same number
(ROOT / "tables/tab_interp_full.tex").write_text("\n".join([r"\begin{table}[p]", r"\caption{Stage~IV output for two models selected by Forge}\label{tab:interpfull}"] + HEAD + la +
  [r"\botrule", r"\end{tabular}", r"\end{table}", r"\begin{table}[p]", r"\addtocounter{table}{-1}", r"\caption{Stage~IV output for two models selected by Forge (continued)}"] + HEAD + no + [r"\botrule", r"\end{tabular}",
  r"\footnotetext{Output of GPT-5.4 with the final Stage~IV prompt, reproduced verbatim apart from typesetting. Each panel shows the technical interpretation (one sentence per term) and the plain-language summary. Panel (a) is the model of Fig.~\ref{fig:case}; panel (b) is the model reported by the first Forge run on the Noordin Top network. Estimates from the first set of evaluation seeds; two values are given for the main effect of office (categories 2 and 3; office 3 has one partner). The attribute \texttt{group} has five categories and \texttt{noordin} two.}",
  r"\end{table}"]) + "\n")

# ---------------- Table (main text): Stage IV output for the Lazega partners model, compact (estimates, mechanisms, plain layer, one limitation)
def compact(fname, est, lim_key):
    p = json.load(open(ROOT / "figures/data" / fname))["parsed"]
    rows = [tt(t["term"]) + " & " + est[t["term"]] + " & " + ", ".join(LAB[l] for l in t["mechanism_labels"]) + r" \\" for t in p["term_interpretations"]]
    lims = [x for x in p["limitations"] if lim_key in x]; assert len(lims) == 1
    rows += [r"\midrule", r"\multicolumn{3}{p{0.9\textwidth}}{\emph{Plain-language summary.} " + esc(p["plain_summary"]) + r"} \\",
             r"\multicolumn{3}{p{0.9\textwidth}}{\emph{Stated limitation (one of " + str(len(p["limitations"])) + r").} " + esc(lims[0]) + r"} \\"]
    return rows
lc = compact("lazega_partners_run1_stage4v3.json",
             {"gwesp(decay=0.5, fixed=TRUE)": "1.51", 'nodematch("Office")': "1.29", 'nodefactor("Office")': "0.28, 1.29", 'nodematch("Practice")': "0.68"},
             "only one actor")
(ROOT / "tables/tab_interp.tex").write_text("\n".join([r"\begin{table}[t]", r"\caption{Stage~IV output for the Lazega partners model}\label{tab:interp}", r"\small",
  r"\begin{tabular}{p{0.4\textwidth}p{0.18\textwidth}p{0.25\textwidth}}", r"\toprule", r"Term & Estimate & Formation process \\", r"\midrule"] + lc + [r"\botrule", r"\end{tabular}",
  r"\footnotetext{Output of GPT-5.4 with the final Stage~IV prompt for the model of Fig.~\ref{fig:case}, reproduced verbatim apart from typesetting; formation processes as labeled in the output. Estimates from the first set of evaluation seeds; the main effect of office has office 1 as reference category and gives values for offices 2 and 3. The technical sentence for each term, the other stated limitations and a second model are given in Table~S10 in Additional file~2.}",
  r"\end{table}"]) + "\n")

# ---------------- Table: readings of terms that are easy to misread (independent set, GPT-5.4, verbatim)
rows = list(csv.DictReader(open(EXP / "analysis/stage4v3_val_sentences_for_judges.csv")))
def find(net, src, rep, term):
    hit = [r for r in rows if r["language_model"] == "GPT-5.4" and r["layer"].startswith("a") and r["network"] == net and r["model_source"] == src and r["rep"] == rep and r["term"] == term]
    assert len(hit) == 1, (net, src, rep, term, len(hit)); return hit[0]
SRC = {"tpe": "TPE", "rand_rand": "random local search", "random": "random sampling", "hill_null": "hill climbing", "stepwise": "forward selection"}
NET = {"faux_dixon": "Faux Dixon High", "lazega_partners": "Lazega partners", "lazega": "Lazega advice"}
ex = [("faux_dixon", "tpe", "3", "mutual", "Read as the number of reciprocated pairs"),
      ("lazega_partners", "rand_rand", "2", 'nodematch("Practice")', "Two categories: read as a match in one category only"),
      ("lazega_partners", "tpe", "3", "gwdegree(decay=0.5, fixed=TRUE)", "Negative read as ties spread evenly"),
      ("lazega", "random", "5", "gwodegree(decay=0.25, fixed=TRUE)", "Positive read as concentration on a few senders"),
      ("lazega_partners", "hill_null", "4", 'nodemix("Practice")', "Read without the reference pairing"),
      ("lazega_partners", "hill_null", "4", 'absdiff("Age")', "Negative read as fewer ties among similar actors")]
body = []
for net, src, rep, term, pit in ex:
    r = find(net, src, rep, term)
    est = "; ".join(x.split("=")[-1].strip() for x in r["estimates"].split(";"))
    body.append(tt(term) + r"\newline{\scriptsize " + NET[net] + ", " + SRC[src] + "}" + " & " + esc(est) + " & " + esc(pit) + " & " + esc(r["text"]) + r" \\")
(ROOT / "tables/tab_readings.tex").write_text("\n".join([r"\begin{table}[t]", r"\caption{Stage~IV readings of terms that are easy to misread}\label{tab:readings}", r"\footnotesize",
  r"\begin{tabular}{p{0.2\textwidth}p{0.08\textwidth}p{0.15\textwidth}p{0.45\textwidth}}", r"\toprule",
  r"Term (network, method) & Estimate & Reading that is easy to get wrong & Technical sentence written by Stage~IV \\", r"\midrule"] + body + [r"\botrule", r"\end{tabular}",
  r"\footnotetext{Models from the independent set: reported by a comparison method on a test network and never interpreted by any version of Stage~IV. Sentences by GPT-5.4 with the final prompt, reproduced verbatim apart from typesetting; each sentence follows the row of the reading table that the type of term, the number of categories and the sign of the estimate determine. Practice has two categories; the reference pairing of \texttt{nodemix} is 1--1.}",
  r"\end{table}"]) + "\n")

# ---------------- Table: scores
(ROOT / "tables/tab_stage4.tex").write_text(r"""\begin{table}[t]
\caption{Fidelity of the Stage~IV interpretations}\label{tab:stage4}
\footnotesize
\begin{tabular}{llrrrrrr}
\toprule
Set & Language model & Models & Labels, F1 & Sign & Reading row & Fit note & Plain wording \\
\midrule
Independent & GPT-5.4 & 311 & 0.999 & 993/1004 & 997/1004 & 230/230 & 310/311 \\
 & Claude Sonnet 5.5 & 311 & 1.000 & 1002/1004 & 1002/1004 & 229/230 & 310/311 \\
Test & GPT-5.4 & 52 & 1.000 & 239/239 & 239/239 & 25/25 & 52/52 \\
 & Claude Sonnet 5.5 & 52 & 1.000 & 239/239 & 239/239 & 25/25 & 52/52 \\
\botrule
\end{tabular}
\footnotetext{Final Stage~IV prompt. Independent: models reported by the comparison methods on the test networks and never seen by any version of Stage~IV. Test: the Forge models of the test networks, on which earlier versions of the prompt were run (evaluation after iteration). Sign: terms returned under their exact name with the sign of their coefficients. Reading row: terms whose reading follows the row of the reading table that the type of term, the number of categories and the sign determine. Fit note: models that are not adequate whose output says so. Plain wording: plain summaries without the listed statistical vocabulary.}
\end{table}
""")
print("tables written")
