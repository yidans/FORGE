import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from h import Src, write, V2

R, C = Src("results.tex"), Src("case_study.tex")
o = []
o.append(r"""%% Results, reorganized into five parts (2026-11-24). The case study is now part of Section 4.2.
\section{Results}\label{sec:results}

\subsection{Recovery of known formation mechanisms (RQ1)}\label{sec:rq1}""")
o.append(R.get("On the 60 simulated networks with a neutral description, Forge recovered"))
o.append(R.get(r"\input{tables/tab_synthetic}"))
o.append(R.get("\\begin{figure}[t]\n\\centering\n\\includegraphics[width=0.82\\textwidth]{figures/fig_recovery.pdf}"))
o.append(R.get("The curve for Forge rises"))
o.append(R.get("The other methods need about three times", [
    ("The other methods need about three times as many fits to reach the same recovery.",
     "The best of the other methods need between two and a half and three and a half times as many fits to reach the same recovery."),
    ("On the empirical networks, with libraries of up to 61 terms, it does not",
     "On the ten empirical networks where it was given 50 fits, with libraries of 23 to 61 terms, it does not")]))
o.append(R.get("The advantage is clearest for generating models"))

o.append(r"\subsection{Model specification across network domains (RQ2)}\label{sec:rq2}")
o.append(R.get("On the 17 test networks, 39 of the 85", [
    ("Forge reported the only adequate models found by any method.",
     "Forge reported the only adequate models found by any method. On Lazega advice and Add Health community 3 the reverse held: single runs of other methods reported an adequate model (TPE on the first, random sampling and TPE on the second) and no Forge run did.")]))
o.append(R.get(r"\input{tables/tab_real}"))
o.append(R.get("\\begin{figure}[t]\n\\centering\n\\includegraphics[width=\\textwidth]{figures/fig_networks.pdf}"))
o.append(R.get("The mean rank gives the same ordering"))
o.append(R.get(r"\input{tables/tab_budget}"))
o.append(R.get("Forge reaches with 12 fits what", [
    ("Forge reaches with 12 fits what the other methods reach with many more.",
     "Forge reaches with 12 fits what the other methods reach with many more. This matters most for forward selection, which evaluates all one-term additions before it adopts one: with libraries of 15 to 111 terms, 12 fits do not complete its first step on any test network.")]))
o.append(R.get("\\begin{figure}[t]\n\\centering\n\\includegraphics[width=0.82\\textwidth]{figures/fig_budget.pdf}"))
o.append(R.get("Network by network, Forge had the best mean rank"))

o.append(r"\subsubsection{Agreement with published and generating models}\label{sec:reference}")
o.append(R.get("On the five networks with a reference model"))
o.append(R.get(r"\input{tables/tab_overlap}"))
o.append(R.get("No method reported exactly the mechanisms"))

o.append(r"\subsubsection{Case study: collaboration among law-firm partners}\label{sec:case}")
o.append(C.get("The Lazega partners network records collaboration"))
o.append(C.get(r"\input{tables/tab_case}"))
o.append(C.get("The path that Forge took in its first run"))
o.append(C.get(r"\begin{figure}[t]"))
o.append(C.get("All five runs ended in the same place"))
o.append(C.get("The office main effect is the substantive addition."))

o.append(r"\subsection{The contributions of language-model proposals and statistical feedback (RQ3)}\label{sec:rq3}")
o.append(R.get("Three analyses locate the gain"))
o.append(R.get(r"\paragraph{Proposals and revisions.}"))
o.append(R.get(r"\input{tables/tab_ablation}"))
o.append(R.get("On the empirical networks the description is informative"))
o.append(R.get(r"\paragraph{Descriptions.}"))
o.append(R.get(r"\input{tables/tab_descriptions}"))
o.append(R.get(r"\paragraph{Names.}", [
    ("The advantage of Forge therefore does not rest on recognizing a data set by its name or its description; the relabelled input still contains the numbers of actors and ties.",
     "The advantage of Forge therefore does not depend on recognizable names or descriptions of a data set. The relabelled input still contains the numbers of actors and ties, so recognition from these numbers cannot be excluded.")]))
o.append(R.get("The three analyses give one answer."))

o.append(r"\subsection{Robustness}\label{sec:robustness}")
o.append(R.get("The ordering of the methods does not depend", [
    (r" \todo{Adequacy recomputed with 50 and with 200 simulated networks.}", "")]))
o.append(R.get(r"\input{tables/tab_sensitivity}"))
o.append(R.get("The rule that a change must improve"))
o.append(R.get("Runs were stable in what they selected."))
o.append(R.get("The results do not depend on the language model"))
o.append(R.get(r"\input{tables/tab_sonnet}"))
o.append(R.get(r"\todo{PBIC of the reported models.}"))

o.append(r"\subsection{Computational efficiency and limits of applicability}\label{sec:cost}")
o.append(r"\subsubsection{Fits, time and cost}")
o.append(R.get("Forge is economical in fits", [
    ("Forge is economical in fits, and its cost per run is small",
     "Forge is economical in fits, and the cost of its language-model calls is small"),
    ("and cost 0.130 US dollars;", "at a mean cost of 0.130 US dollars;"),
    ("so a method that needs half as many fits takes about half the time.",
     "so the time of a run there is set by its number of fits.")]))
o.append(R.get(r"\input{tables/tab_cost}"))
o.append(r"\subsubsection{Dense and large networks}\label{sec:scope}")
o.append(R.get("On five test networks no method reported", [
    ("On the first three, which belong to the extended set, this held at every number of fits up to 50,",
     "On the first three this held at every number of fits up to 50 (on Faux Magnolia High, single runs of two other methods were adequate with more fits),")]))
o.append(R.get(r"\input{tables/tab_large}"))
o.append(R.get("The records show three specific reasons"))
R.get("A further analysis separates the proposed mechanisms")
o.append(r"""A further analysis separates the proposed mechanisms from their estimation. We removed the dependence terms from the first Stage~I proposal of every Forge run on the large networks, which leaves the edge count and the attribute terms, and evaluated the reduced models with the reported models of random sampling and TPE. The reduced models were usable in 14 of 15 runs, so the attribute terms that Forge proposed can be estimated once the dependence terms are set aside. They improved the fit little. On CollegeMsg the reduced models had a smaller discrepancy than the edge-count model (1764 to 1996 against 2434) and a better mean rank than the models of both other methods. On Email-Eu-core they also ranked better than both, but with the same discrepancy as the edge-count model: the other two methods reported no usable model in three of their six runs. On Caltech36 the reduced model halved the discrepancy of the edge-count model (10700 against 21354) and remained ten times further from the data than the main-effect model found by TPE (1010). On Twitch RU the reduced models were level with the other methods, and on Bitcoin Alpha the reduced model was the edge count alone. Estimated again under the final evaluation, with more restarts and a longer time limit, none of the 27 Stage~I proposals on the large networks was usable (Additional file~2).""")
o.append(r"""We also tested the second and third reasons directly. On the five large networks, Stage~I was additionally given the mean degree of the actors in each category of every categorical attribute, and the sentence of the Stage~III prompt that asks for structural terms first was replaced; everything else was as in the frozen workflow. With these changes Forge fitted attribute terms more often (50 of 105 fits against 35 of 105) and tried a categorical main effect in three of the six runs on the two networks whose library contains one, against one of six. None of the fits with such a term was usable, no run reported an adequate model, and the mean rank was better than that of the frozen workflow on two networks and equal on three. This check was made on the networks from which the diagnosis came, so it is not a test on new data. Its reading is nevertheless clear. The failure on these networks has two parts: Forge did not arrive at the attribute main effects that matter at this scale, and the terms it did propose could not be estimated. Changing the prompt addresses the first part and not the second.""")
write("results.tex", o)
for s in (R, C):
    print(s.name, "unused:", s.unused())
