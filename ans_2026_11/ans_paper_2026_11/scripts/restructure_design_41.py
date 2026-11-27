#!/usr/bin/env python3
"""Section 4.1 restructure (2026-11-26, 19:00): subsubsections for development data, simulated,
test and larger networks; Reference models and Neutral labels as paragraphs under Test networks;
Jaccard definition -> 4.3; larger-network budget -> 4.2; prompt development -> 4.3 Interpretation outcomes;
data availability sentence at the end of 4.1.  Every old string must occur exactly once.
"""
import sys
from pathlib import Path

p = Path("sections/design.tex")
s = p.read_text()

larger_old = (r"""\paragraph{Larger networks.}
To examine the limits of the approach, we consider five additional networks with 769 to 4385 actors. Because individual fits take between 20 and 100 minutes, we compare Forge with two search methods, random sampling and the tree-structured Parzen estimator (TPE, Section~\ref{sec:methods}), using seven fits and three runs per method. All network data are publicly available, with sources and preprocessing described in Additional file~2.

""")
jaccard_old = (r"""We measure agreement using the Jaccard index, the proportion of effects appearing in either model that are shared by both. Each effect is identified by its term family and, where applicable, its attribute. This comparison assesses agreement with reference specifications without assuming that they are the only valid models.

""")
interp_dev_old = (r"""The interpretation procedure is developed and evaluated separately from model specification because Stage~IV operates on fitted models without modifying their specifications or estimates. We distinguish between models used to develop the interpretation prompt and those used for its independent evaluation (Section~\ref{sec:analysis}).

""")

E = [
    (r"\paragraph{Development data and language model selection.}\label{sec:freezing}",
     r"\subsubsection{Development data and experimental settings}\label{sec:freezing}"),
    (interp_dev_old, ""),
    ("\\paragraph{Simulated networks.}\n", "\\subsubsection{Simulated networks}\\label{sec:simulated}\n"),
    ("\\paragraph{Test networks.}\n", "\\subsubsection{Test networks}\\label{sec:testnets}\n"),
    (larger_old, ""),
    (jaccard_old, ""),
    ("\\subsection{Comparison methods and fitting budgets}",
     r"""\subsubsection{Larger networks}\label{sec:large}
To examine the limits of the approach, we consider five additional networks with 769 to 4385 actors, on which individual fits are considerably more expensive than on the test networks (Section~\ref{sec:budgets}).

All network data used in this study are publicly available, with sources and preprocessing described in Additional file~2.

\subsection{Comparison methods and fitting budgets}"""),
    (r"TPE, run with Optuna \citep{akiba2019optuna}, uses",
     r"The tree-structured Parzen estimator (TPE), run with Optuna \citep{akiba2019optuna}, uses"),
    ("Each method is run five times per test network and three times per large network, with different search seeds.",
     "On the five larger networks, where a single fit takes between 20 and 100 minutes, Forge is compared with random sampling and TPE using seven fits. Each method is run five times per test network and three times per large network, with different search seeds."),
    ("and on all 17 test networks.\n",
     r"""and on all 17 test networks. On the five test networks with reference specifications (Section~\ref{sec:testnets}), agreement is measured by the Jaccard index, the proportion of effects appearing in either model that are shared by both, with effects identified as for exact recovery. This comparison assesses agreement with reference specifications without assuming that they are the only valid models.
"""),
    (r"\paragraph{Interpretation outcomes.} We evaluate whether the explanations of Stage~IV agree with the fitted models and whether the plain-language summaries follow the language requirements. The evaluation uses two sets of distinct fitted models reported after 12 fits.",
     r"\paragraph{Interpretation outcomes.} The interpretation procedure is developed and evaluated separately from model specification, because Stage~IV operates on fitted models without modifying their specifications or estimates. We evaluate whether the explanations of Stage~IV agree with the fitted models and whether the plain-language summaries follow the language requirements. The evaluation distinguishes models used to develop the interpretation prompt from models used for its independent evaluation, and both sets consist of distinct fitted models reported after 12 fits."),
]
bad = []
for old, new in E:
    n = s.count(old)
    if n != 1:
        bad.append(f"{n}x: {old[:80]!r}")
        continue
    s = s.replace(old, new)
if bad:
    sys.exit("NOT APPLIED:\n" + "\n".join(bad))
if "--dry-run" not in sys.argv:
    p.write_text(s)
print("ok", len(E), "edits")
