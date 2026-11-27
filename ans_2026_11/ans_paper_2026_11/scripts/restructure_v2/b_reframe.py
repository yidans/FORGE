import sys, pathlib, re, json
ROOT = pathlib.Path.home() / "mnt/FORGE"
V2 = ROOT / "ans_paper_2026_11"; NEW = V2 / "sections"
RUNS = ROOT / "experiments/ans_2026_11/runs/ans-p5/stage4v2"

def blocks(n):
    s = (NEW / n).read_text()
    return [x.strip("\n") for x in re.split(r"\n[ \t]*\n", s) if x.strip()]
def chk(b, i, prefix):
    assert b[i].startswith(prefix), (i, prefix, b[i][:80]); return b[i]
def rep(t, pairs):
    for o, n in pairs:
        assert t.count(o) == 1, (o[:70], t.count(o)); t = t.replace(o, n)
    return t
def write(n, parts):
    (NEW / n).write_text("\n\n".join(parts) + "\n"); print("wrote", n)

M = blocks("methods.tex"); R = blocks("results.tex"); I = blocks("introduction.tex"); D = blocks("discussion.tex")

# =============================================================== Section 3: framework
fw = [r"""%% Section 3: the Forge framework (split from Methods, 2026-11-24 night).
\section{The Forge framework}\label{sec:problem}""",
 rep(chk(M, 1, "This section formalizes"), [("describes how Forge uses a language model within these rules, and sets out the experimental design.",
     "and describes the four stages of Forge, from candidate specifications to a plain-language reading of the selected model.")])]
fw += M[2:19]                      # 3.1 and 3.2 without the final evaluation
assert M[19].startswith(r"\subsubsection{Evaluation of reported models}")
fw.append(r"\subsection{LLM-guided specification and interpretation}\label{sec:forge}"); chk(M, 21, r"\subsection{LLM-guided specification and refinement}")
fw += M[22:45]
write("framework.tex", fw)

# =============================================================== Section 4: experimental design
rq = chk(M, 47, "The experiments ask whether")
rq = rep(rq, [("The experiments ask whether guidance by a language model improves ERGM specification, in three questions.",
               "The experiments ask whether language models can help researchers build and understand ERGMs, in four questions."),
              ("recognizable names and descriptions?\n\\end{description}",
               "recognizable names and descriptions?\n\\item[RQ4] Can a language model translate fitted ERGMs into plain-language explanations that remain faithful to the statistical results?\n\\end{description}"),
              ("Three supporting analyses accompany them:", "Supporting analyses address")])
freeze = chk(M, 54, "The prompts and the language model were chosen")
evalp = chk(M, 20, "Search and final evaluation are separate.")
s4 = rep(chk(M, 65, "Stage~IV is evaluated on every distinct model"), [
  ("for the geometrically weighted degree terms, whether each sentence gives the reading fixed in the prompt.",
   "for the geometrically weighted degree terms, whether each sentence gives the reading fixed in the prompt. The unit of the sign score is the term: a term with several coefficients, such as a main effect with one coefficient per category, is scored as positive when all its coefficients are positive, negative when all are negative and mixed otherwise (one of the 239 terms is mixed). The evaluation was run once the benchmark of RQ1 to RQ3 was complete.")])
de = [r"""%% Section 4: experimental design (split from Methods, 2026-11-24 night).
\section{Experimental design}\label{sec:design}""",
 r"\label{sec:rqs}" + rq,
 r"\subsection{Networks and experimental settings}\label{sec:data}",
 chk(M, 56, r"\input{tables/tab_networks}")] + M[57:63] + [
 r"\paragraph{Development data, test data and freezing.}\label{sec:freezing} " + freeze,
 r"\subsection{Comparison methods and fitting budgets}\label{sec:methods}",
 chk(M, 49, r"Table~\ref{tab:methods} lists the methods."), chk(M, 50, r"\begin{table}[t]"),
 r"\paragraph{Budgets and repetitions.}\label{sec:budgets} " + chk(M, 52, "Results are reported after 7"),
 r"\subsection{Evaluation protocol}\label{sec:analysis}",
 r"\paragraph{Final evaluation of reported models.}\label{sec:final-eval} " + evalp,
 r"\paragraph{Outcomes.} " + chk(M, 64, "For the simulated networks the outcome is exact recovery"),
 r"\paragraph{Interpretations.} " + s4]
write("design.tex", de)

# =============================================================== Section 5: results
case = R[22:28]; assert case[0].startswith("The Lazega partners network records")
r = [r"""%% Results in five parts (2026-11-24 night): robustness folded into 5.2 and 5.3; the Lazega case study is the end-to-end example of 5.4.
\section{Results}\label{sec:results}

\subsection{Forge recovers known formation mechanisms with fewer fits (RQ1)}\label{sec:rq1}"""]
r += R[2:8]
r += [r"\subsection{Forge finds more adequate models across network domains (RQ2)}\label{sec:rq2}"] + R[9:17]
r += [r"\paragraph{Robustness to the scoring choices.}\label{sec:robustness} " + chk(R, 42, "The ordering of the methods does not depend"),
      chk(R, 43, r"\input{tables/tab_sensitivity}"), chk(R, 45, "Runs were stable"), chk(R, 48, r"\todo{PBIC")]
r += R[17:21]
r += [r"\subsection{Initial proposals and diagnostic feedback play complementary roles (RQ3)}\label{sec:rq3}",
      rep(chk(R, 29, "Three analyses locate the gain"), [("Three analyses locate the gain:",
          "Language-model proposals and diagnostic-guided revisions contribute to ERGM specification in different ways. Where the description is informative, the first proposal is often already adequate; where it is uninformative or misleading, the revisions remove the terms that the data do not support and raise the quality of the selected model. Three analyses establish this:")])]
r += R[30:37]
r += [r"\paragraph{A second language model.}\label{sec:secondllm} " + chk(R, 46, "The results do not depend on the language model"), chk(R, 47, r"\input{tables/tab_sonnet}"),
      r"\paragraph{Local optima.} " + chk(R, 44, "The rule that a change must improve")]
r += [r"\subsection{From fitted models to plain-language explanations (RQ4)}\label{sec:interp}", chk(R, 38, "Stage~IV turns each selected model")]
r += [r"\subsubsection{An end-to-end example: collaboration among law-firm partners}\label{sec:case}",
      rep(case[0], [("Table~\\ref{tab:case} sets this specification beside", "The network shows Forge at work from the first proposal to the plain-language reading. Table~\\ref{tab:case} sets the published specification beside")])] + case[1:]
r += [r"""Stage~IV completes the example (Table~\ref{tab:interp}, panel a). It restates the selected model in the terms of the firm: partners in the same office and in the same practice are more likely to collaborate, partners in two of the offices collaborate more overall, and collaboration closes among partners who share collaborators. Panel (b) shows the same step for co-authorship among Swiss political scientists. There Stage~IV reads the positive degree estimate as a more even spread of co-authorship across researchers, following the fixed reading, and states co-authorship within four institutions and among researchers with more publications in the terms of the setting. Each sentence names the actors and the relation, cites the term it rests on, and keeps to what the estimate says. The pair of outputs gives two levels of reading: the sentences per term let an analyst check each statement against the fitted model, and the summary states the result for a reader who knows the setting.""",
      chk(R, 40, r"\input{tables/tab_interp}")]
r += [r"\subsection{Computational efficiency and limits of applicability}\label{sec:cost}"] + R[50:]
write("results.tex", r)

# Table 12: panel (b) -> Swiss political scientists (rep3)
def esc(t):
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$"), ("|", r"$|$")]:
        t = t.replace(a, b)
    return t
LAB = {"closure": "Closure", "homophily": "Homophily", "actor_attribute": "Attribute", "reciprocity": "Reciprocity",
       "degree": "Degree", "two_path": "Two-path", "dyadic_covariate": "Dyadic covariate"}
def panel(net, rep_, title, est):
    rr = json.load(open(RUNS / net / "gpt54" / rep_ / "llm_calls/0_stage4v2.json")); p = rr["parsed"]
    terms = [t["term"] for t in p["term_interpretations"]]
    rows = [r"\multicolumn{4}{l}{\emph{" + title + r"}} \\"]
    for t in p["term_interpretations"]:
        sent = esc(t["interpretation"])
        for term in sorted(terms, key=len, reverse=True):
            sent = sent.replace(esc(term), r"\texttt{" + esc(term) + "}")
        rows.append(r"\texttt{" + esc(t["term"]) + "} & " + est[t["term"]] + " & " + ", ".join(LAB[l] for l in t["mechanism_labels"]) + " & " + sent + r" \\")
    rows.append(r"\multicolumn{4}{p{0.94\textwidth}}{\emph{Summary.} " + esc(p["summary"]) + r"} \\")
    return rows
la = panel("lazega_partners", "rep2", "(a) Lazega partners: collaboration among 36 partners of a law firm; adequate model", {
    "gwesp(decay=0.5, fixed=TRUE)": "1.43", 'nodematch("Office")': "1.34", 'nodefactor("Office")': "0.30, 1.17",
    'nodematch("Practice", diff=TRUE)': "0.47, 0.98"})
sw = panel("swiss_coauthor", "rep3", "(b) Swiss political scientists: co-authorship among 156 researchers; adequate model", {
    "gwesp(decay=0.5, fixed=TRUE)": "1.62", "gwdegree(decay=0.5, fixed=TRUE)": "1.18", 'nodematch("inst_geneva_uni")': "0.58",
    'nodematch("inst_lausanne_iepi")': "1.76", 'nodematch("inst_zurich_eth")': "1.12", 'nodematch("inst_zurich_ipz")': "0.87",
    'nodecov("num_publications")': "0.024"})
tab = "\n".join([r"\begin{table}[p]", r"\caption{Stage~IV output for two models selected by Forge}\label{tab:interp}", r"\footnotesize",
 r"\begin{tabular}{p{0.24\textwidth}p{0.07\textwidth}p{0.1\textwidth}p{0.45\textwidth}}",
 r"\toprule", r"Term & Estimate & Mechanism & Interpretation written by Stage~IV \\", r"\midrule"] + la + [r"\midrule"] + sw +
 [r"\botrule", r"\end{tabular}",
  r"\footnotetext{Output of GPT-5.4, reproduced verbatim apart from typesetting. Panel (a) is the Forge model of Table~\ref{tab:case}, the model reported most often on this network; panel (b) is one of the four distinct models that Forge reported on the Swiss political scientists network. Estimates from the first set of evaluation seeds; two values are given for terms with two coefficients (office categories 2 and 3; practice categories 1 and 2).}",
  r"\end{table}"])
(V2 / "tables/tab_interp.tex").write_text(tab + "\n"); print("wrote tab_interp.tex")

# =============================================================== Introduction
fig = r"""\begin{figure}[t]
\centering
\resizebox{\textwidth}{!}{%
\begin{tikzpicture}[
  box/.style={draw, rounded corners=2pt, align=center, text width=2.45cm, minimum height=2.9cm, font=\footnotesize, inner sep=3pt},
  llm/.style={box, fill=teal!12}, stat/.style={box, fill=blue!8}, io/.style={box, fill=gray!10},
  out/.style={draw, rounded corners=2pt, align=center, text width=2.45cm, minimum height=1.5cm, font=\footnotesize, inner sep=3pt, fill=orange!12},
  arr/.style={-{Stealth[length=2mm]}, thick}]
\node[io] (in) {\textbf{Input}\\[3pt] Observed network, its attributes and a short description of the setting\\[3pt] \emph{What do we know about this network?}};
\node[llm, right=0.5cm of in] (s1) {\textbf{Stage I}\\ Candidate specification\\[3pt] \emph{Which mechanisms might explain the network?}\\[3pt] {\scriptsize language model}};
\node[stat, right=0.5cm of s1] (s2) {\textbf{Stage II}\\ Statistical evaluation\\[3pt] \emph{Which models does the data support?}\\[3pt] {\scriptsize ERGM software, fixed rule}};
\node[llm, right=0.6cm of s2] (s3) {\textbf{Stage III}\\ Diagnostic refinement\\[3pt] \emph{How can the model be improved?}\\[3pt] {\scriptsize language model proposes, fixed rule decides}};
\node[llm, right=0.5cm of s3] (s4) {\textbf{Stage IV}\\ Post-fit interpretation\\[3pt] \emph{What does the selected model tell us?}\\[3pt] {\scriptsize language model}};
\node[out, below=0.7cm of s3] (o1) {\textbf{Statistical model}\\ Estimates, diagnostics and search history};
\node[out, below=0.7cm of s4] (o2) {\textbf{Plain-language explanation}\\ How ties form in the setting};
\draw[arr] (in) -- (s1); \draw[arr] (s1) -- (s2);
\draw[arr] ([yshift=5mm]s2.east) -- ([yshift=5mm]s3.west); \draw[arr] ([yshift=-5mm]s3.west) -- ([yshift=-5mm]s2.east);
\draw[arr] (s3) -- (s4); \draw[arr] (s3) -- (o1); \draw[arr] (s4) -- (o2);
\end{tikzpicture}}
\caption{Forge from input to output. A language model proposes candidate specifications (Stage~I) and one-term revisions (Stage~III) and interprets the selected model (Stage~IV); ERGM software fits and evaluates every proposal, and a fixed rule decides which models are kept (Stages~II and~III). Forge returns the selected statistical model with its diagnostics and search history, together with a plain-language explanation of what it says about how ties form. Figure~\ref{fig:workflow} shows the stages in detail.}\label{fig:overview}
\end{figure}"""
interp_par = r"""A fitted model is a further step from an answer. ERGMs represent formation mechanisms through statistics with a clear meaning, yet turning fitted terms and coefficient estimates into statements about the setting calls for statistical training: the analyst must know what each term counts, how the sign and size of its estimate are read given the other terms, and whether the model reproduces the observed network. Some readings are easy to reverse; the sign of geometrically weighted degree terms, for example, is often read the wrong way round in applied work \citep{levy2016gwdegree}. Interpretable statistics become understandable results through this expertise, and the need for it limits both the use of ERGMs and the communication of their findings to researchers outside network statistics."""
intro = I[:4] + [interp_par, I[4]]
intro.append(rep(chk(I, 5, "We therefore introduce Forge"), [
  ("a system for ERGM specification. Given a network and a domain description, Forge follows a propose--fit--diagnose--refine cycle. The LLM proposes candidate explanations and model changes, statistical tools fit and evaluate the resulting ERGMs, and fixed rules determine which changes are retained.",
   "a system for ERGM specification and interpretation. Given a network and a domain description, Forge works in four stages (Fig.~\\ref{fig:overview}). The LLM proposes candidate explanations (Stage~I), statistical tools fit and evaluate the resulting ERGMs (Stage~II), the LLM revises the model in response to its diagnostics while fixed rules determine which changes are retained (Stage~III), and the LLM states the selected model in plain language (Stage~IV)."),
  ("After refinement, Forge returns the selected ERGM, its diagnostics, a human-readable interpretation of the selected mechanisms, and the complete record of the search. This reduces manual trial-and-error while keeping model selection tied to statistical evidence.",
   "Forge returns the selected ERGM, its diagnostics, a plain-language interpretation of the selected mechanisms, and the complete record of the search. This reduces manual trial and error while keeping model selection tied to statistical evidence, and it gives the researcher the result in the terms of the setting.")]))
intro.append(fig)
intro.append(rep(chk(I, 6, "The question of this paper is"), [
  ("whether language models can improve how statistical models of network formation are built.", "whether language models can help researchers build and understand statistical models of network formation."),
  ("We ask three questions.", "We ask four questions.")]))
intro.append(rep(chk(I, 7, r"\begin{description}"), [("\n\\end{description}",
  "\n\\item[RQ4] \\emph{Can a language model translate fitted ERGMs into plain-language explanations that remain faithful to the statistical results?} On the 52 distinct models that Forge reported on the test networks, GPT-5.4 named exactly the mechanisms implied by the terms of every model, cited all 239 terms exactly and stated the sign of every coefficient correctly. Its sentences on geometrically weighted degree terms gave the reading of \\citet{hunter2007curved} and \\citet{levy2016gwdegree}.\n\\end{description}")]))
intro.append(rep(chk(I, 8, "Two further analyses support these answers."), [
  ("added a main effect of office that lowered BIC from 513.3 to 502.6 (Section~\\ref{sec:case}).",
   "added a main effect of office that lowered BIC from 513.3 to 502.6, and Stage~IV stated the result in the terms of the firm (Section~\\ref{sec:case}).")]))
intro.append(r"""Taken together, these results show that language models can help researchers identify and understand statistically supported explanations of network formation, by guiding ERGM specification, refining models through statistical feedback, and interpreting the selected models in plain language. The language model contributes the order in which specifications are tried, the reason for each of them and the reading of the result; the statistical rules decide which models are kept; and the record of proposals, reasons and fits makes the path to the reported model reproducible.""")
chk(I, 9, "Taken together")
intro.append(chk(I, 10, "Forge is a tool for exploration."))
chk(I, 11, "The contributions of this work")
intro.append(r"""The contributions of this work are as follows:
\begin{itemize}
\item \emph{An integrated framework for ERGM specification and interpretation.} We formulate ERGM specification as a constrained search over structural mechanisms and covariate effects and introduce Forge, a four-stage workflow that leads from the description of a network through candidate mechanisms and statistical evaluation to a plain-language reading of the selected model, and records every step. A language model proposes and revises specifications, and fixed statistical rules decide which models are kept: goodness of fit is a threshold, and BIC ranks the models that pass it.
\item \emph{Efficient and statistically grounded model specification.} With the same small number of fits, guidance by a language model recovers more known generating mechanisms on simulated networks and identifies more adequate models on 17 test networks than five search methods without a language model, which need about two and a half times as many fits to draw level where they do. Informative descriptions make the first proposal effective, diagnostic feedback corrects proposals made from uninformative or misleading descriptions, and the advantage holds with neutral labels in place of data set and attribute names and with a second language model. On dense and large networks the analysis shows what a successful search requires: first models built from attribute terms, including main effects, and an estimator suited to dependence terms at that scale.
\item \emph{Plain-language interpretation grounded in the fitted model.} Forge states each selected mechanism and its estimated effect in the language of the setting, with fixed readings for terms whose sign is easy to misread, so that readers without ERGM training can follow the result. On the 52 models that Forge reported on the test networks, the interpretations reproduced the mechanisms, the terms and the coefficient signs of the fitted models.
\end{itemize}
These findings suggest that language models can reduce the manual trial and error of ERGM specification and help researchers understand the fitted models, making statistically grounded network modelling more accessible and reproducible.""")
chk(I, 12, r"Section~\ref{sec:background} reviews")
intro.append(r"""Section~\ref{sec:background} reviews ERGMs and the specification problem, model selection, and work on language models and networks. Section~\ref{sec:problem} defines the specification space and the rule that ranks models and describes the four stages of Forge. Section~\ref{sec:design} sets out the experimental design and Section~\ref{sec:results} the results. Section~\ref{sec:discussion} discusses what they imply for building and understanding network models.""")
intro = [rep(I[0], [("main message, contributions and outline rewritten 2026-11-24.", "reframed around specification and interpretation 2026-11-24 night.")])] + intro[1:]
write("introduction.tex", intro)

# =============================================================== Discussion and conclusion
D[2] = rep(chk(D, 2, "The experiments were designed"), [
  ("whether a language model can improve how statistical models of network formation are built. It can.",
   "whether language models can help researchers build and understand statistical models of network formation. They can."),
  ("on the simulated networks they were, in 47 of 60 cases, exactly the generating mechanisms.",
   "on the simulated networks they were, in 47 of 60 cases, exactly the generating mechanisms. Stage~IV then stated the selected models in the language of their settings, faithful to every term and coefficient sign.")])
D[12] = chk(D, 12, "These properties bear on who can use ERGMs.")
D[12] = r"""These properties bear on who can use ERGMs, and Forge addresses two barriers. The first is building a model. Manual specification asks the analyst to know which terms exist, which combinations can be estimated and how to read the diagnostics, and to keep track of what has been tried; Forge takes over this bookkeeping and most of the trial and error. The second is reading the model. Stage~IV states each selected mechanism and its estimated effect in the language of the setting, with fixed readings for terms whose sign is easy to misread, so that a researcher who knows the setting can follow what the fitted model says about it, and the sentences per term let an analyst check each statement against the estimates. The analyst keeps the judgment about whether a selected mechanism is credible. The results suggest that language models can reduce the manual trial and error of ERGM specification and help researchers understand the fitted models, making statistically grounded network modelling more accessible and reproducible."""
D[15] = rep(chk(D, 15, "The study fixes several choices"), [("gave the same conclusions (Section~\\ref{sec:robustness})", "gave the same conclusions (Section~\\ref{sec:secondllm})")])
D[18] = rep(chk(D, 18, "Specifying an ERGM requires a judgment"), [
  ("Specifying an ERGM requires a judgment about which mechanisms are plausible and a judgment about whether a model can be estimated and fits.",
   "Building an ERGM requires a judgment about which mechanisms are plausible and a judgment about whether a model can be estimated and fits, and using it requires a reading of what the fitted model says about the setting."),
  ("and a second language model gave the same conclusions.",
   "and a second language model gave the same conclusions. Stage~IV stated the 52 models selected on the test networks in plain language and reproduced every mechanism, term and coefficient sign of the fitted models."),
  ("These findings suggest that language models can reduce the manual trial and error involved in ERGM specification, making statistically grounded network modelling more accessible and reproducible.",
   "These findings suggest that language models can reduce the manual trial and error of ERGM specification and help researchers understand the fitted models, making statistically grounded network modelling more accessible and reproducible.")])
write("discussion.tex", D)

# =============================================================== Abstract
a = (NEW / "abstract.tex").read_text()
a = rep(a, [
  ("but specifying one depends on expert judgment and manual trial and error: the analyst must decide which mechanisms are plausible and find terms that can be estimated and reproduce the observed network. We ask whether language models can improve this process.",
   "but building one and reading the fitted model both depend on expertise: the analyst must decide which mechanisms are plausible, find terms that can be estimated and reproduce the observed network, and translate the fitted coefficients into statements about the setting. We ask whether language models can help researchers find and understand statistically supported explanations of network formation."),
  ("We compare Forge with five search methods that use no LLM, counting every attempted fit. ", "We compare Forge with five search methods without an LLM, counting every attempted fit. "),
  (" and the LLM calls of a run cost about 0.13 US dollars.", "."),
  ("These findings suggest that language models can reduce the manual trial and error involved in ERGM specification, making statistically grounded network modelling more systematic, accessible and reproducible.",
   "These findings suggest that language models can reduce the trial and error of ERGM specification and help researchers understand the fitted models, making statistically grounded network modelling more accessible and reproducible."),
])
(NEW / "abstract.tex").write_text(a); print("abstract ok")

# =============================================================== Title and inputs
for f in ("main.tex", "preview.tex"):
    s = (V2 / f).read_text()
    s = s.replace("Forge: Language-model-guided specification of exponential random graph models with statistical verification",
                  "Forge: Language-model-guided specification and interpretation of exponential random graph models")
    s = s.replace("[Language-model-guided specification of ERGMs]", "[Language-model-guided specification and interpretation of ERGMs]")
    s = rep(s, [("\\input{sections/methods}\n", "\\input{sections/framework}\n\\input{sections/design}\n")])
    (V2 / f).write_text(s); print("title/input", f, s.count("and interpretation of exponential"))
