import pathlib, json, re
ROOT = pathlib.Path.home() / "mnt/FORGE"
V2 = ROOT / "ans_paper_2026_11"; NEW = V2 / "sections"
RUNS = ROOT / "experiments/ans_2026_11/runs/ans-p5/stage4v2"
def patch(path, pairs):
    s = path.read_text()
    for o, n in pairs:
        assert s.count(o) == 1, (path.name, o[:70], s.count(o)); s = s.replace(o, n)
    path.write_text(s); print("patched", path.name, len(pairs))

# ---------------------------------------------------------------- Table 13: Forge column = run 1 (the run of Fig. 6)
(V2 / "tables/tab_case.tex").write_text(r"""\begin{table}[t]
\caption{Three models for the Lazega partners network}\label{tab:case}
\small
\begin{tabular}{lrrr}
\toprule
Term & Published & Forge, run 1 & Forward selection \\
\midrule
Edges & $-$4.97 (0.39) & $-$5.63 (0.44) & $-$3.37 (0.18) \\
Shared partners (GWESP), decay 0.5 & 1.47 (0.23) & 1.51 (0.24) &  \\
Same office & 0.86 (0.18) & 1.29 (0.20) &  \\
Same practice & 0.61 (0.18) & 0.68 (0.18) &  \\
Office category 2, main effect &  & 0.28 (0.09) &  \\
Office category 3, main effect &  & 1.29 (0.32) &  \\
Shared partners (GWESP), decay 1 &  &  & 0.72 (0.07) \\
\midrule
BIC & 513.6 & 503.1 & 533.9 \\
Runs reporting this model &  & 1 of 5 & 3 of 5 \\
\botrule
\end{tabular}
\footnotetext{Estimates with standard errors in brackets, from the first set of evaluation seeds. All three models are adequate. Forge: the model reported by the run shown in Fig.~\ref{fig:case}, the published specification with a main effect of office; the other four runs reported the same terms with practice homophily by category or as a mixing term (BIC 502.0). Forward selection: the model reported most often after 12 fits. BIC: the larger of the two values from the two sets of seeds.}
\end{table}
""")
print("wrote tab_case.tex (hand-edited; make_tables.py would overwrite)")

# ---------------------------------------------------------------- Table 14: (a) run 1, (b) Noordin Top run 1 (all sentences checked)
def esc(t):
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$"), ("|", r"$|$")]:
        t = t.replace(a, b)
    return t
LAB = {"closure": "Closure", "homophily": "Homophily", "actor_attribute": "Attribute", "reciprocity": "Reciprocity",
       "degree": "Degree", "two_path": "Two-path", "dyadic_covariate": "Dyadic covariate"}
def panel(net, rep_, title, est):
    p = json.load(open(RUNS / net / "gpt54" / rep_ / "llm_calls/0_stage4v2.json"))["parsed"]
    terms = [t["term"] for t in p["term_interpretations"]]
    rows = [r"\multicolumn{4}{l}{\emph{" + title + r"}} \\"]
    for t in p["term_interpretations"]:
        sent = esc(t["interpretation"])
        for term in sorted(terms, key=len, reverse=True):
            sent = sent.replace(esc(term), r"\texttt{" + esc(term) + "}")
        first = r"\texttt{" + esc(t["term"]).replace("(", "(\\allowbreak ", 1).replace(", ", ",\\allowbreak{} ") + "}"
        rows.append(first + " & " + est[t["term"]] + " & " + ", ".join(LAB[l] for l in t["mechanism_labels"]) + " & " + sent + r" \\")
    rows.append(r"\multicolumn{4}{p{0.94\textwidth}}{\emph{Summary.} " + esc(p["summary"]) + r"} \\")
    return rows
la = panel("lazega_partners", "rep1", "(a) Lazega partners: collaboration among 36 partners of a law firm; adequate model", {
    "gwesp(decay=0.5, fixed=TRUE)": "1.51", 'nodematch("Office")': "1.29", 'nodefactor("Office")': "0.28, 1.29", 'nodematch("Practice")': "0.68"})
no = panel("noordin_top", "rep1", "(b) Noordin Top: communication and coordination among 79 members of a covert organization; adequate model", {
    "gwesp(decay=0.5, fixed=TRUE)": "1.92", "gwdegree(decay=0.5, fixed=TRUE)": "1.29", 'nodematch("group")': "0.45", 'nodematch("noordin")': "0.77"})
(V2 / "tables/tab_interp.tex").write_text("\n".join([r"\begin{table}[p]", r"\caption{Stage~IV output for two models selected by Forge}\label{tab:interp}", r"\footnotesize",
 r"\begin{tabular}{p{0.24\textwidth}p{0.07\textwidth}p{0.1\textwidth}p{0.45\textwidth}}", r"\toprule",
 r"Term & Estimate & Mechanism & Interpretation written by Stage~IV \\", r"\midrule"] + la + [r"\midrule"] + no + [r"\botrule", r"\end{tabular}",
 r"\footnotetext{Output of GPT-5.4, reproduced verbatim apart from typesetting. Panel (a) is the model of Table~\ref{tab:case} and Fig.~\ref{fig:case}; panel (b) is the model reported by the first Forge run on the Noordin Top network. Estimates from the first set of evaluation seeds; two values are given for the main effect of office (categories 2 and 3). The attribute \texttt{group} has five categories and \texttt{noordin} two.}",
 r"\end{table}"]) + "\n"); print("wrote tab_interp.tex")

# ---------------------------------------------------------------- Table: application settings
(V2 / "tables/tab_apps.tex").write_text(r"""\begin{table}[t]
\caption{What Forge selected in six application settings}\label{tab:apps}
\footnotesize
\begin{tabular}{p{0.15\textwidth}p{0.13\textwidth}p{0.09\textwidth}p{0.3\textwidth}p{0.22\textwidth}}
\toprule
Setting & Network & Adequate runs & Mechanisms in all five Forge runs & In some runs \\
\midrule
Organizational collaboration & Lazega partners & 5 (5) & Closure; same office; office main effect; practice homophily & \\
Covert organization & Noordin Top & 5 (4) & Closure; same group; same value of \texttt{noordin} & More even degree distribution (3); contact count (2); fewer isolates (2); two-paths (2) \\
Scientific collaboration & Swiss political scientists & 5 (2) & Closure; same affiliation status at institutions or cities; more ties for researchers with more publications & More even degree distribution (4); similar share of English publications (3); fewer isolates (1) \\
Student friendship & van de Bunt students & 5 (4) & Reciprocity; closure; incoming nominations spread more evenly; same gender; same smoking status & Similar study programme (2) \\
Policy communication & Chemicals policy & 1 (1) & Reciprocity; closure; same organization type; two observed relations as dyadic covariates & Third dyadic covariate (1); outgoing ties spread more evenly or concentrated (1 each); same policy level (2) \\
Organizational e-mail & Enron, Manufacturing & 0 (0) & No adequate model by any method (Section~\ref{sec:scope}) & \\
\botrule
\end{tabular}
\footnotetext{Adequate runs: Forge runs (of 5) whose reported model after 12 fits is adequate; in brackets the largest number among the five other methods (Table~\ref{tab:real}). Mechanisms are listed with the direction of their estimates; ``more even'' and ``concentrated'' follow the reading of geometrically weighted degree terms in Section~\ref{sec:stage4}. For binary attributes, ``same'' includes pairs in which neither actor has the attribute.}
\end{table}
"""); print("wrote tab_apps.tex")

# ---------------------------------------------------------------- Results: case text -> run 1; Noordin panel; applications subsection
patch(NEW / "results.tex", [
 ("Table~\\ref{tab:case} sets the published specification beside the models that Forge and forward selection reported most often after 12 fits.",
  "Table~\\ref{tab:case} sets the published specification beside the model reported by the Forge run followed below and the model that forward selection reported most often after 12 fits."),
 ("BIC fell again, from 513.3 to 502.6 during the search.",
  "BIC fell again, from 513.3 to 502.6 during the search. This model, the published specification with a main effect of office, is the one the run reported (Table~\\ref{tab:case})."),
 ("(estimate 1.17, standard error 0.34), and the same-office effect is larger than in the published specification (1.34 against 0.86).",
  "(estimate 1.29, standard error 0.32), and the same-office effect is larger than in the published specification (1.29 against 0.86)."),
 ("Panel (b) shows the same step for co-authorship among Swiss political scientists. There Stage~IV reads the positive degree estimate as a more even spread of co-authorship across researchers, following the fixed reading, and states co-authorship within four institutions and among researchers with more publications in the terms of the setting.",
  "Panel (b) shows the same step for the Noordin Top network, which records communication and coordination among members of a covert organization. There Stage~IV reads the positive degree estimate as a more even spread of ties across actors, following the fixed reading, and the two matching terms as more ties within the same group and between actors with the same value of the binary attribute \\texttt{noordin}."),
 ("\\input{tables/tab_interp}",
  "\\input{tables/tab_interp}\n\n"
  "\\subsubsection{Selected models across application settings}\\label{sec:applications}\n\n"
  "The same workflow returns models that speak to the questions of each field (Table~\\ref{tab:apps}). In the law firm, collaboration is more likely within an office and within a practice and among partners who share collaborators, and partners in two of the offices collaborate more overall. In the Noordin Top network, communication and coordination are more likely among actors who share partners and within the same group, and in three runs ties are spread more evenly across actors than the other terms imply. Among Swiss political scientists, co-authorship is more likely among researchers with shared co-authors and with the same institutional or city affiliation status, and researchers with more publications have more co-authors. In the van de Bunt student network, friendship nominations are reciprocated, close among friends of friends, and are more likely within gender and within smoking status, with incoming nominations spread evenly across students. On the chemicals policy network, information exchange is reciprocated, closes in triads, follows the type of organization and two other relations recorded among the same actors, and one Forge run reached an adequate model, as did one run of random sampling. The two organizational e-mail networks mark the boundary of the current approach (Section~\\ref{sec:scope}). Each row describes models selected on one network, and each is a set of candidate mechanisms for analysts of that field to examine on further data (Section~\\ref{sec:exploration}).\n\n"
  "\\input{tables/tab_apps}"),
])

# ---------------------------------------------------------------- Introduction: running example
patch(NEW / "introduction.tex", [
 ("Interpretable statistics become understandable results through this expertise, and the need for it limits both the use of ERGMs and the communication of their findings to researchers outside network statistics.",
  "Interpretable statistics become understandable results through this expertise, and the need for it limits both the use of ERGMs and the communication of their findings to researchers outside network statistics.\n\n"
  "Consider a researcher who studies collaboration among the partners of a corporate law firm \\citep{lazega2001collegial} and wants to know whether partners collaborate more when they work in the same office, practise the same area of law, or already share collaborators. Answering these questions with an ERGM means deciding which effects to include, finding a model that reproduces the observed network, and reading the fitted coefficients as statements about the firm. We follow this example through the paper: Section~\\ref{sec:forge} uses it to illustrate the four stages, and Section~\\ref{sec:case} reports the complete run."),
])

# Figure 1: add the running example under each stage
patch(NEW / "introduction.tex", [
 ("\\node[outbox, below=0.7cm of s3] (o1)", "ex/.style={draw, dashed, rounded corners=2pt, align=center, text width=2.45cm, minimum height=1.9cm, font=\\scriptsize, inner sep=3pt},\n\\node[outbox, below=2.9cm of s3] (o1)"),
])
s = (NEW / "introduction.tex").read_text()
s = s.replace("\\node[outbox, below=0.7cm of s4] (o2)", "\\node[outbox, below=2.9cm of s4] (o2)")
s = s.replace("ex/.style={draw, dashed, rounded corners=2pt, align=center, text width=2.45cm, minimum height=1.9cm, font=\\scriptsize, inner sep=3pt},\n", "")
s = s.replace("  arr/.style={-{Stealth[length=2mm]}, thick}]",
              "  arr/.style={-{Stealth[length=2mm]}, thick},\n  ex/.style={draw, dashed, rounded corners=2pt, align=center, text width=2.45cm, minimum height=1.9cm, font=\\scriptsize, inner sep=3pt}]")
ex = r"""\node[ex, below=0.35cm of in] (e0) {\emph{Law firm:} 36 partners, 115 collaboration ties; office, practice and four further attributes};
\node[ex, below=0.35cm of s1] (e1) {Closure, same office, same practice, differences in activity};
\node[ex, below=0.35cm of s2] (e2) {First proposal adequate; BIC 520.1};
\node[ex, below=0.35cm of s3] (e3) {Drop the degree term: BIC 513.3; add a main effect of office: BIC 502.6};
\node[ex, below=0.35cm of s4] (e4) {``within-office and within-practice matching, and office-based differences in overall tie propensity''};
"""
s = s.replace("\\draw[arr] (in) -- (s1);", ex + "\\draw[arr] (in) -- (s1);")
s = s.replace("\\draw[arr] (s3) -- (o1); \\draw[arr] (s4) -- (o2);", "\\draw[arr] (e3) -- (o1); \\draw[arr] (e4) -- (o2);")
s = s.replace("Figure~\\ref{fig:workflow} shows the stages in detail.}\\label{fig:overview}",
              "Dashed boxes: the law-firm example followed through the paper (Section~\\ref{sec:case}); BIC during the search, and an excerpt of the Stage~IV summary. Figure~\\ref{fig:workflow} shows the stages in detail.}\\label{fig:overview}")
(NEW / "introduction.tex").write_text(s); print("figure 1 example row:", s.count("node[ex,"))

# ---------------------------------------------------------------- Framework: law-firm example in Stages II and III
patch(NEW / "framework.tex", [
 ("The pool of candidates contains only the language model's own proposals.",
  "The pool of candidates contains only the language model's own proposals. In the law-firm example, the preferred proposal, the published specification with a degree term added, was adequate at the first fit."),
 ("The prompt has two branches that mirror the ranking rule.",
  "In the law-firm example, Stage~III first removed the degree term, whose estimate was small relative to its standard error, and then added a main effect of office; each change lowered BIC (Fig.~\\ref{fig:case}).\n\nThe prompt has two branches that mirror the ranking rule."),
])

# ---------------------------------------------------------------- Discussion: applications and the running example
patch(NEW / "discussion.tex", [
 ("These conditions describe much applied work.",
  "These conditions describe much applied work, and the application settings of Table~\\ref{tab:apps} show what the workflow returns there: in a law firm, a covert organization, a scientific community and a student cohort, Forge selected adequate models in all five runs and named mechanisms in the vocabulary of each setting."),
 ("The analyst keeps the judgment about whether a selected mechanism is credible.",
  "In the law-firm example, the researcher who asked whether partners collaborate more within an office receives a fitted model that answers yes, an additional finding that two offices collaborate more overall, and the record of how the model was reached. The analyst keeps the judgment about whether a selected mechanism is credible."),
])
