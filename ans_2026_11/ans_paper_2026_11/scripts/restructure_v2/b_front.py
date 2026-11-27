import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from h import Src, write, V2, NEW, OLD

# ---------------------------------------------------------------- abstract
write("abstract.tex", [r"""%% Abstract: at most 350 words, no citations. Rewritten 2026-11-24 around the main message; numbers unchanged (NUMBERS_intro_abstract.md).
Exponential random graph models (ERGMs) are a principal statistical framework for testing explanations of how networks form, but specifying one depends on expert judgment and manual trial and error: the analyst must decide which mechanisms are plausible and then find a combination of terms that can be estimated and reproduces the observed network. We ask whether language models can improve this process. We present Forge (Formation-Oriented Reasoning with Guarded ERGMs), in which a large language model (LLM) proposes candidate specifications from summaries of a network and a short description and revises them in response to goodness-of-fit (GOF) diagnostics, while fixed statistical rules decide which models are kept: a model must converge and pass a density check, a calibrated GOF test decides whether it is adequate, and adequate models are compared by BIC. We compare Forge with five search methods that use no LLM, counting every attempted fit. On 60 simulated networks with known generating models, Forge recovers the generating mechanisms exactly on 47 within 12 fits, against 9 to 33 for the other methods; the best of them needs 31 fits to reach 47. On 17 test networks from organizational, political, e-mail and school settings, 13 observed and four simulated from ERGMs fitted to school data, 39 of 85 Forge runs report an adequate model after 12 fits, against 10 to 25 for the other methods, and Forge ranks better than each method on at least 11 of the 12 networks where any method finds an adequate model (Holm-adjusted $p=0.002$). Where the description of a network is informative, the first proposal carries the gain; where it is uninformative or misleading, the revisions carry it, by removing terms that the data do not support. The advantage remains when data set and attribute names are replaced by neutral labels and when a second LLM is used, and the LLM calls of a run cost about 0.13 US dollars on average. On dense and large networks no method found an adequate model. These findings suggest that language models can reduce the manual trial and error involved in ERGM specification, making statistically grounded network modelling more systematic, accessible and reproducible."""])

# ---------------------------------------------------------------- introduction
I = Src("introduction.tex")
o = [r"""%% Introduction. Paragraphs 1-5 as before; main message, contributions and outline rewritten 2026-11-24.
%% Every number is traced in NUMBERS_intro_abstract.md.
\section{Introduction}\label{sec:intro}"""]
o.append(I.get("Web and social systems form networks"))
o.append(I.get("Several statistical frameworks"))
o.append(I.get("The remaining difficulty is choosing"))
o.append(I.get("Existing ERGM search and model-selection methods"))
o.append(I.get("We therefore introduce Forge", [
    ("After refinement, Forge returns the selected ERGM, its diagnostics, and a human-readable interpretation.",
     "After refinement, Forge returns the selected ERGM, its diagnostics, and the complete record of the search.")]))
o.append(I.get("We evaluate Forge on 60 simulated networks", [
    ("We evaluate Forge on 60 simulated networks",
     "The question of this paper is whether language models can improve how statistical models of network formation are built. We evaluate Forge on 60 simulated networks")]))
o.append(I.get(r"\begin{description}"))
o.append(I.get("Two further analyses support these answers.") + r""" On a law-firm collaboration network with a published specification, one run of Forge reached the published model at its fourth fit and then added a main effect of office that lowered BIC from 513.3 to 502.6 (Section~\ref{sec:case}).""")
o.append(r"""Taken together, these results show that combining the reasoning of a language model with statistical evaluation makes ERGM specification a more systematic and efficient process for identifying statistically supported explanations of network formation, with less manual trial and error. The language model contributes the order in which specifications are tried and the reason for each of them; the statistical rules decide which models are kept; and the record of proposals, reasons and fits makes the path to the reported model reproducible.""")
o.append(I.get("Forge is a tool for exploration."))
I.get("Specific contributions in this work are as follows:")
o.append(r"""The contributions of this work are as follows:
\begin{itemize}
\item We formulate ERGM specification as a constrained search over structural mechanisms and covariate effects and introduce Forge, in which a language model proposes specifications and one-term revisions and fixed statistical rules decide which of them are kept. Statistical adequacy is a prerequisite for model selection: goodness of fit is a threshold, and BIC ranks the models that pass it.
\item We show that, with the same small number of fits, guidance by a language model recovers more known generating mechanisms on simulated networks and identifies more adequate models on 17 test networks than five search methods without a language model, which need about two and a half times as many fits to draw level where they do.
\item We show what the language model contributes and under what conditions. Informative descriptions make the first proposal effective, and diagnostic feedback corrects proposals made from uninformative or misleading descriptions. The advantage does not depend on recognizable data set names or on one language model, and it does not extend to dense and large networks, where estimation is the limit.
\end{itemize}
These findings suggest that language models can reduce the manual trial and error involved in ERGM specification, making statistically grounded network modelling more accessible and reproducible.""")
I.get(r"Section~\ref{sec:background} reviews")
o.append(r"""Section~\ref{sec:background} reviews ERGMs and the specification problem, model selection, and work on language models and networks. Section~\ref{sec:problem} defines the specification space and the rule that ranks models, describes Forge, and sets out the experimental design. Section~\ref{sec:results} reports the results, and Section~\ref{sec:discussion} discusses what they imply for the practice of network modelling.""")
write("introduction.tex", o)
print("intro unused:", I.unused())

# ---------------------------------------------------------------- background: four subsections -> two
B = Src("background.tex")
b = B.b
idx = {k: next(i for i, x in enumerate(b) if x.startswith(k)) for k in [
    r"\subsection{ERGMs: estimation and specification}", r"\subsection{Search and model selection}",
    r"\subsection{Interpretation in applied ERGMs}", r"\subsection{Large language models and network structure}"]}
i1, i2, i3, i4 = idx.values()
head = b[:i1]; ergm = b[i1 + 1:i2]; sel = b[i2 + 1:i3]; prac = b[i3 + 1:i4]; llm = b[i4 + 1:]
assert len(prac) == 2 and len(sel) == 3, (len(prac), len(sel))
o = head + [r"\subsection{ERGMs and the specification problem}\label{sec:bg-ergm}"] + ergm + prac
o += [r"\subsection{Automated model selection and language models}\label{sec:bg-selection}"] + sel + llm
write("background.tex", o)

# ---------------------------------------------------------------- discussion and conclusion
S = Src("discussion.tex")
o = [r"""%% Discussion in three parts (2026-11-24), and Conclusion.
\section{Discussion}\label{sec:discussion}

\subsection{Implications for ERGM specification}\label{sec:when}

The experiments were designed to answer one question: whether a language model can improve how statistical models of network formation are built. Within clear limits, it can. Placed inside fixed statistical rules, a language model made the search for an ERGM specification more efficient, reaching with 12 fits what the best search without it reached with 29 to 31, and more systematic, since every proposal comes with a stated reason and every decision to keep a model is made by a rule. What the search found were not only models that fit: on the simulated networks they were, in 47 of 60 cases, exactly the generating mechanisms."""]
o.append(S.get("The results identify the conditions under which"))
o.append(S.get("These conditions describe much applied work."))
o.append(S.get("A Forge run cost about 0.13 US dollars", [
    ("A Forge run cost about 0.13 US dollars and made about ten calls to the language model.",
     "A Forge run made about ten calls to the language model, at a mean cost of about 0.13 US dollars.")]))
o.append(S.get("The two stages do different work"))
o.append(S.get("This division matches the two judgments"))
S.get("The statistical checks decide among the models")
o.append(r"""The statistical checks decide among the models that are proposed, and the prompts decide which models are proposed. The complete record of each run makes this visible. Forge proposed homophily wherever the attribute summaries pointed to it and proposed attribute main effects only after a model was adequate, because the Stage~I input reports the share of ties within categories and the Stage~III prompt asks for structural terms first. Both properties are a sentence in a prompt and a statistic in an input, and both can be changed and tested in the same framework. We did so on the large networks (Section~\ref{sec:scope}): with the changed input and prompt Forge tried attribute terms more often, and the fits still failed, which places the limit on those networks in estimation more than in the prompt. More generally, a workflow of this kind turns specification practice into something that can be written down, varied and compared: a rule of thumb such as ``repair structure before adding attributes'' becomes a line in a prompt whose effect on the fitted models can be measured.""")

o.append(r"\subsection{Exploratory network modelling and reproducibility}\label{sec:exploration}")
o.append(S.get("Forge is a tool for exploration."))
o.append(S.get("The reported model has been selected on the network"))
o.append(r"""These properties bear on who can use ERGMs. Manual specification asks the analyst to know which terms exist, which combinations can be estimated and how to read the diagnostics, and to keep track of what has been tried. Forge takes over this bookkeeping and most of the trial and error, and it leaves with the analyst the judgment about whether a selected mechanism is credible. We did not study users, so we cannot say how much this helps analysts with less training. The results suggest that language models can reduce the manual trial and error involved in ERGM specification and so make statistically grounded network modelling more accessible and reproducible.""")

o.append(r"\subsection{Limitations and future directions}\label{sec:nextsteps}")
o.append(r"""The results have limits. On five test networks and on all five large networks no method reported an adequate model, and on these dense or large networks Forge had no advantage (Section~\ref{sec:scope}). On the 17 test networks fewer than half of the Forge runs reported an adequate model, and on small libraries forward selection reaches the same models when it is given enough fits. Four of the 17 test networks were themselves simulated from ERGMs. The evaluation under two sets of seeds checks the stability of estimation and simulation and is not a validation on independent data, and the adequacy test was run with sets of 100 simulated networks only. Neutral labels show that the advantage does not depend on recognizable names; they cannot exclude recognition of a data set from its numbers of actors and ties. The interpretation that the language model can write for the selected model was not evaluated.""")
o.append(S.get("The study fixes several choices"))
o.append(S.get("Four extensions follow directly", [
    (r"Four extensions follow directly from the results. The first is a version of Stage~I that sees mean degree by attribute category and proposes smaller first models, aimed at the dense and large networks of Section~\ref{sec:scope}. The second is estimation designed for such networks, since no method produced an adequate model there with the present estimator.",
     r"Four extensions follow from the results. The first is estimation designed for the dense and large networks of Section~\ref{sec:scope}, since no method produced an adequate model there with the present estimator and changing the prompts did not alter that. The second is a version of Stage~I that proposes smaller first models and is given evidence for attribute main effects, so that the search on such networks starts from models that can be estimated.")]))

o.append(r"\section{Conclusion}\label{sec:conclusion}")
o.append(S.get("Specifying an ERGM requires a judgment", [
    ("Forge is suited to networks on which fits are costly and the library of candidate terms is large, and it leaves the analyst with an adequate candidate model and a complete record of how it was reached.",
     "The approach is suited to networks on which fits are costly and the library of candidate terms is large, and it does not yet reach dense and large networks, where estimation is the limit. It leaves the analyst with an adequate candidate model and a complete record of how it was reached. These findings suggest that language models can reduce the manual trial and error involved in ERGM specification, making statistically grounded network modelling more accessible and reproducible.")]))
write("discussion.tex", o)
print("discussion unused:", S.unused())

# ---------------------------------------------------------------- declarations, preview, main, tables
d = (OLD / "declarations.tex").read_text()
for old, new in [
    ("reported models. the runs with the second language model", "reported models; the runs with the second language model"),
    ("Supplementary tables: numerical settings,", "Supplementary tables: the rules that build the term library; the inputs of the language model; settings of the final evaluation; the comparison of language models on the development data; numerical settings,")]:
    assert d.count(old) == 1, old; d = d.replace(old, new)
(NEW / "declarations.tex").write_text(d)
for f in ("preview.tex", "main.tex"):
    s = (V2 / f).read_text()
    for old, new in [("\\input{sections/problem}\n", "\\input{sections/methods}\n"), ("\\input{sections/forge}\n", ""),
                     ("\\input{sections/design}\n", ""), ("\\input{sections/case_study}\n", "")]:
        assert s.count(old) == 1, (f, old); s = s.replace(old, new)
    (V2 / f).write_text(s)
t = (V2 / "tables/tab_real.tex").read_text()
assert t.count(r"Section~\ref{sec:problem}") == 1
(V2 / "tables/tab_real.tex").write_text(t.replace(r"Section~\ref{sec:problem}", r"Section~\ref{sec:ranking}"))
r = (NEW / "results.tex").read_text()
old = "Changing the prompt addresses the first part and not the second."
assert r.count(old) == 1
(NEW / "results.tex").write_text(r.replace(old, "Changing the input and the prompt moved the proposals part of the way towards such terms and did nothing for their estimation."))
print("done")
