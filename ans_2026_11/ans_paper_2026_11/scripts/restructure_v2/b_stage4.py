import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from h import NEW

def patch(name, pairs):
    p = NEW / name; s = p.read_text()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old))
        s = s.replace(old, new)
    p.write_text(s); print("patched", name, len(pairs))

patch("methods.tex", [
    ("Figure~\\ref{fig:workflow} shows the Forge workflow, which has three stages.",
     "Figure~\\ref{fig:workflow} shows the Forge workflow, which has four stages."),
    ("The output is the selected ERGM with its estimates and diagnostics, together with the complete history of the search.",
     "Stage~IV translates the selected ERGM into a human-readable interpretation of how ties form in the observed network. The output is the selected ERGM with its estimates, diagnostics and interpretation, together with the complete history of the search."),
    ("The language model is used in Stages~I and~III, while Stage~II contains no language-model call.",
     "The language model is used in Stages~I, III and~IV, while Stage~II contains no language-model call."),
    ("ranks higher. The selected ERGM can then be put into words by the language model (top right); this step follows model selection and serves as a reading aid for the analyst.",
     "ranks higher; Stage~IV interprets the selected ERGM in terms of formation mechanisms."),
    ("its largest goodness-of-fit residuals by family of statistics; every model fitted so far with its status & A short diagnosis; three one-term changes (add, remove or replace) in order of preference \\\\\n",
     "its largest goodness-of-fit residuals by family of statistics; every model fitted so far with its status & A short diagnosis; three one-term changes (add, remove or replace) in order of preference \\\\\nStage IV & The selected specification and its fitted coefficients & The formation mechanism of each term and a reading of its estimated effect \\\\\n"),
    ("10 & Return the best-ranked model among those fitted, and $H$ \\\\",
     "10 & $\\hat M\\leftarrow$ best-ranked model among those fitted \\\\\n11 & \\emph{Stage IV.} $I\\leftarrow\\mathrm{Interpret}(\\hat M,\\ \\hat\\theta)$: the mechanism and reading of each term \\\\\n12 & Return $\\hat M$, $I$ and $H$ \\\\"),
    ("\\multicolumn{2}{l}{\\textbf{Output:} reported specification and search history $H$} \\\\",
     "\\multicolumn{2}{l}{\\textbf{Output:} reported specification $\\hat M$, its interpretation $I$ and search history $H$} \\\\"),
    ("\\paragraph{Interpretation of the selected model.}\\label{sec:stage4} Once model selection is complete, the language model can also map each term of the selected ERGM to its formation mechanism and describe the estimated effect in words, for example \\texttt{gwesp} as a tendency for ties to form between actors with shared partners. This step leaves the specification, the coefficients and the goodness-of-fit results unchanged and serves as a reading aid for the analyst; its evaluation belongs to a study with users.",
     "\\subsubsection{Stage IV: post-fit interpretation}\\label{sec:stage4}\n\nStage~IV runs once model selection is complete. Given the final specification and its fitted coefficients, the language model maps each selected term to its formation mechanism and gives a human-readable interpretation of the estimated effect. For example, \\texttt{mutual} is described as a tendency for ties to be reciprocated, \\texttt{gwesp} as a tendency for ties to form between actors with shared partners, and \\texttt{nodematch} as a tendency for ties to occur between actors with the same attribute value. Stage~IV works on the fixed result of Stages~I to~III: the specification, the coefficients and the goodness-of-fit results stay as selected, so the interpretation is a reading of the statistical result. The experiments of this paper evaluate the selection made by Stages~I to~III; an assessment of the interpretations by analysts who work with ERGMs is described in Section~\\ref{sec:nextsteps}."),
])
# Stage IV section after the settings paragraph: move it to follow Stage III, before "Reported model, budget ..."
p = NEW / "methods.tex"; s = p.read_text()
start = s.index("\\subsubsection{Stage IV: post-fit interpretation}")
block = s[start:].split("\n\n\\subsubsection{Research questions}")[0] if False else None
# find end of the Stage IV block: up to the next \subsection or \subsubsection after it
nxt = min(i for i in [s.find("\n\\subsection", start + 10), s.find("\n\\subsubsection", start + 10)] if i != -1)
blk = s[start:nxt].rstrip("\n")
s = s[:start] + s[nxt:].lstrip("\n")
anchor = "\\subsubsection{Reported model, budget and language model settings}"
assert s.count(anchor) == 1
s = s.replace(anchor, blk + "\n\n" + anchor)
s = s.replace("\n\n\n\n", "\n\n").replace("\n\n\n", "\n\n")
p.write_text(s); print("moved Stage IV block")

patch("introduction.tex", [
    ("After refinement, Forge returns the selected ERGM, its diagnostics, and the complete record of the search.",
     "After refinement, Forge returns the selected ERGM, its diagnostics, a human-readable interpretation of the selected mechanisms, and the complete record of the search."),
    ("17 empirical test networks and five larger networks,",
     "17 empirical test networks (13 observed networks and four simulated from ERGMs fitted to school data) and five larger networks,"),
    ("and introduce Forge, in which a language model proposes specifications and one-term revisions and fixed statistical rules decide which of them are kept.",
     "and introduce Forge, a four-stage workflow in which a language model proposes specifications and one-term revisions, fixed statistical rules decide which of them are kept, and the selected model is interpreted in terms of formation mechanisms."),
    ("and the analysis of dense and large networks identifies estimation as the step that limits every method there.",
     "and the analysis of dense and large networks shows what a successful search there requires: first models built from attribute terms, including main effects, and an estimator suited to dependence terms at that scale."),
])

patch("results.tex", [
    ("Together with the reduced models, this identifies estimation as the step that limits every method on these networks: proposals can be redirected through the input and the prompt, and an estimator suited to networks of this size is what will turn them into fitted models.",
     "Together with the reduced models, this points to two requirements for these networks: first models built from attribute terms, including the main effects that gave TPE its best model on Caltech36, and an estimator that can fit dependence terms at this scale. The input and the prompt move the proposals towards the first; the second calls for estimation methods designed for large networks."),
])

patch("discussion.tex", [
    ("which shows that the prompt steers the proposals and identifies estimation as the limiting step on those networks.",
     "which shows that the prompt steers the proposals; turning those proposals into fitted models there calls for an estimator designed for networks of that size."),
    ("there, estimation with the present estimator limits every method (Section~\\ref{sec:scope}), which makes estimation the first target for further work.",
     "there, the proposals centred on dependence terms that the present estimator could not fit, and attribute main effects improved the fit most (Section~\\ref{sec:scope}). Both observations set the first targets for further work."),
    ("Section~\\ref{sec:scope}, where estimation is the step that limits every method.",
     "Section~\\ref{sec:scope}, where dependence terms at this scale could not be fitted with the present estimator."),
])
