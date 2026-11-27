import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from h import Src, write, V2

P, F, D = Src("problem.tex"), Src("forge.tex"), Src("design.tex")
o = []
o.append(r"""%% Methods: the former Problem, Forge and Experimental design sections, merged (2026-11-24).
\section{Methods}\label{sec:problem}

This section formalizes ERGM specification as a constrained search problem, defines how one specification is evaluated and how evaluated models are ranked, describes how Forge uses a language model within these rules, and sets out the experimental design. We consider simple, static networks with binary ties and no self-loops. Networks may be directed or undirected, and node attributes $x$ are treated as fixed. All methods in the comparison, with or without a language model, share the definitions of Sections~\ref{sec:space} and~\ref{sec:evaluation}.

\subsection{ERGM specification as a constrained search problem}\label{sec:space}""")
o.append(P.get("In most empirical ERGM studies"))
o.append(P.get("Let\n\\begin{equation}"))
o.append(P.get("A specification $M$ is a subset"))
o.append(P.get(r"The raw \texttt{triangle} term"))
o.append(P.get("If $|U(G,x)|=p$"))
lib_old = P.get("The library of a network is produced")
o.append(r"""The library of a network is produced by fixed rules from the network and its attributes, so it is the same for every method.\label{sec:library} It contains geometrically weighted shared-partner and degree terms at three fixed decay values and a count of isolates; for directed networks, reciprocity and the directed forms of these terms; for each attribute, the homophily, main-effect, mixing and difference terms that its type allows; and other relations observed on the same actors as dyadic covariates. A term is included only if it can be computed on the network. The complete rules are given in Additional file~2. The libraries of the networks in Table~\ref{tab:networks} have between 13 and 111 terms.""")
o.append(r"\paragraph{Problem statement.}\label{sec:statement} " + P.get(r"\emph{Given an observed network"))
o.append(P.get(r"One \emph{fit} is one attempt"))

o.append(r"\subsection{Statistical evaluation and model selection}\label{sec:evaluation}")
o.append(r"\subsubsection{Evaluating one specification}")
o.append(P.get("Evaluating a specification means"))
o.append(r"\subsubsection{Adequacy}\label{sec:adequacy}")
o.append(P.get("For bin $k$ of the three distributions"))
o.append(r"\subsubsection{Ranking models: adequacy first, then BIC}\label{sec:ranking}")
o.append(P.get("Models are ranked by one rule.", [(r" \todo{PBIC: add the pseudo-BIC of the reported models once computed.}", "")]))
o.append(P.get("Goodness of fit is therefore a threshold") + " All methods in the comparison are ranked by this rule, so the rule by itself favours none of them.")
o.append(r"\subsubsection{Evaluation of reported models}\label{sec:final-eval}")
eval_old = D.get("Search and final evaluation are separate.")
o.append(r"""Search and final evaluation are separate. During the search, each method sees the evaluation described above, with seeds fixed per network. Every reported model is then estimated again from scratch, with its own seeds, longer Markov chains and five sets of 100 simulated networks for goodness of fit. The chain lengths were set from convergence diagnostics, are the same for all methods and networks, and are listed in Additional file~2. The evaluation is run under two independent sets of seeds. A reported model counts as usable only if it is usable under both and as adequate only if it is adequate under both; its discrepancy and BIC are the less favourable of the two values. The two sets of seeds check that a verdict is stable under the randomness of estimation and simulation; they are not a validation on independent data. Under this evaluation, 896 of the 918 usable reported models on the test networks also satisfy the stricter convergence criterion of 0.1. All results below use this evaluation.""")

o.append(r"\subsection{LLM-guided specification and refinement}\label{sec:forge}")
o.append(r"\subsubsection{Overview}\label{sec:overview}")
F.get(r"Figure~\ref{fig:workflow} shows the overall Forge workflow.")
o.append(r"""Figure~\ref{fig:workflow} shows the Forge workflow, which has three stages. Stage~I uses the language model to reason about plausible explanations for how ties form and translate them into a small set of candidate ERGM specifications. Stage~II fits and evaluates these candidates using statistical tools, removes models that fail the required checks, and selects the best-ranked candidate. Stage~III iteratively refines the selected model through a feedback loop. At each refinement round, the language model receives the current statistical results and proposes changes of a single term. The revised model is then fitted and evaluated, and the change is kept only if the revised model ranks strictly higher under the rule of Section~\ref{sec:ranking}. The output is the selected ERGM with its estimates and diagnostics, together with the complete history of the search.""")
o.append(F.get("The language model is used in Stages~I and~III"))
o.append(F.get(r"\begin{figure}[t]", [
    ("ranks higher; Stage~IV interprets the fixed final ERGM in terms of formation mechanisms.",
     "ranks higher. The selected ERGM can then be put into words by the language model (top right); this step takes no part in model selection and is not evaluated here."),
    ("Section~\\ref{sec:evaluation}.}", "Section~\\ref{sec:evaluation}; the best candidate is selected by the ranking rule of Section~\\ref{sec:ranking}.}")]))
o.append(F.get("\\begin{table}[t]\n\\caption{The Forge search procedure}"))
o.append(r"\subsubsection{What the language model is given}\label{sec:inputs}")
inputs_old = F.get(r"Table~\ref{tab:inputs} lists the inputs.")
o.append(r"""The language model never sees the network itself. It receives summary statistics of the network, summaries of each attribute, a description of the setting in two or three sentences that say who the actors are, what a tie records and what the attributes are, and the term library in full; only terms from the library are accepted (Table~\ref{tab:inputs}). For each categorical attribute the summary gives the number of actors in each category, the share of ties that fall within a category, the share expected if ties were placed without regard to the attribute, and the ratio of the two. Additional file~1 contains the prompts and one complete example of the input.""")
o.append(F.get("\\begin{table}[t]\n\\caption{What the language model receives and returns}"))
o.append(r"\subsubsection{Stage I: candidate specification generation}\label{sec:stage1}")
o.append(F.get("Stage~I turns the network context"))
o.append(F.get("For each mechanism the prompt requires"))
o.append(r"\subsubsection{Stage II: statistical screening and selection}\label{sec:stage2}")
o.append(F.get(r"Every candidate includes \texttt{edges}"))
o.append(r"\subsubsection{Stage III: diagnostic refinement}\label{sec:stage3}")
o.append(F.get("Stage~III starts from the model selected"))
o.append(F.get("Given this state and the original network context"))
o.append(F.get("The edit is retained only if"))
o.append(F.get("The prompt has two branches"))
o.append(r"\subsubsection{Reported model, budget and language model settings}\label{sec:budget}")
o.append(F.get("After $b$ fits, the reported model"))
o.append(r"\label{sec:settings}" + F.get("All results for Forge use one language model", [
    ("It was called with temperature 0 and a fixed seed for every call,",
     "It was called with temperature 0 and with a seed that is fixed for every call and differs between the repeated runs on a network,")]))
F.get("Stage~IV runs only after model selection")
o.append(r"""\paragraph{Interpretation of the selected model.}\label{sec:stage4} Once model selection is complete, the language model can also map each term of the selected ERGM to its formation mechanism and describe the estimated effect in words, for example \texttt{gwesp} as a tendency for ties to form between actors with shared partners. This step does not modify the specification, the coefficients or the goodness-of-fit results. It is a convenience for the analyst and is not evaluated in this paper.""")

o.append(r"\subsection{Experimental design and evaluation}\label{sec:design}")
o.append(r"\subsubsection{Research questions}\label{sec:rqs}")
o.append(D.get("The experiments answer three questions.", [
    ("The experiments answer three questions.",
     "The experiments ask whether guidance by a language model improves ERGM specification, in three questions.")]))
o.append(r"\subsubsection{Methods compared}\label{sec:methods}")
o.append(D.get(r"Table~\ref{tab:methods} lists the methods.", [
    ("evaluates every single-term addition, adopts the best one,",
     "evaluates every single-term addition in random order, adopts the best one,")]))
o.append(D.get("\\begin{table}[t]\n\\caption{Methods compared}"))
o.append(r"\subsubsection{Budgets and repetitions}\label{sec:budgets}")
o.append(D.get("Results are reported after 7 and after 12 fits.", [
    ("The methods without a language model were also run to 50 fits, and forward selection was run until it stopped by its own rule, so that",
     "The methods without a language model were also run to 50 fits on the simulated networks and on ten of the test networks, and on the simulated networks forward selection was run until it stopped by its own rule, so that"),
    ("Every method was run five times on every small network and three times on the large networks, with different search seeds.",
     "Every method was run five times on every small network and three times on the large networks, with different search seeds; for Forge the seed passed to the language model differs between runs.")]))
o.append(r"\subsubsection{Development data, test data and freezing}\label{sec:freezing}")
o.append(D.get("The prompts and the language model were chosen on development data only", [
    (r"(Table~\ref{tab:llm})", "(Additional file~2)")]))
D.get(r"\input{tables/tab_llm}")
o.append(r"\subsubsection{Data}\label{sec:data}")
o.append(D.get(r"\input{tables/tab_networks}"))
o.append(D.get(r"\paragraph{Empirical networks.}", [
    (r"\paragraph{Empirical networks.}", r"\paragraph{Test networks.}"),
    ("with term libraries containing 15 to 111 terms.",
     "with term libraries containing 15 to 111 terms. Thirteen are observed networks and four, the Faux networks, were simulated from ERGMs fitted to school friendship data. For brevity we refer to the 17 together as empirical networks, in contrast to the simulated networks that we generated ourselves.")]))
o.append(D.get("The test networks enter the analyses at three levels"))
o.append(D.get("Three points about individual networks", [
    (r"The four Faux networks were simulated from ERGMs fitted to school friendship data and are distributed with the \texttt{ergm} package,",
     r"The four Faux networks are distributed with the \texttt{ergm} package,")]))
o.append(D.get(r"\paragraph{Simulated networks.}"))
o.append(D.get(r"\paragraph{Reference models.}"))
o.append(D.get(r"\paragraph{Neutral labels.}"))
o.append(r"\subsubsection{Analysis}\label{sec:analysis}")
o.append(D.get("For the simulated networks the outcome is exact recovery", [
    ("with the Wilcoxon signed-rank test and Holm's correction",
     "with the two-sided Wilcoxon signed-rank test, using its exact null distribution, and Holm's correction")]))
write("methods.tex", o)
for s in (P, F, D):
    print(s.name, "unused:", s.unused())

# material moved out of the main text -> Additional file 2
llm_tab = (V2 / "tables/tab_llm.tex").read_text()
(V2 / "additional/additional_file_2_method_details.md").write_text(
"# Additional file 2: details of the methods (moved from the main text, 2026-11-24)\n\n"
"The main text gives these points in short form (Sections 3.1, 3.2, 3.3 and 3.4). The paragraphs below are the full versions and are unchanged.\n\n"
"## M-a. Rules that build the term library (main text: Section 3.1)\n\n" + lib_old + "\n\n"
"## M-b. Inputs of the language model (main text: Section 3.3 and Table 2)\n\n" + inputs_old + "\n\n"
"## M-c. Settings of the final evaluation (main text: Section 3.2)\n\n" + eval_old + "\n\n"
"## M-d. Language models compared on the development data (main text: Section 3.4; LaTeX source of the table)\n\n```latex\n" + llm_tab + "```\n")
print("wrote additional_file_2_method_details.md")
