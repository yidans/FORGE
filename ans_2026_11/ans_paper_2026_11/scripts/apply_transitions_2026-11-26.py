#!/usr/bin/env python3
"""Transitions and plain-language explanations of terms (2026-11-26 evening).
Each old string must occur exactly once in the current file; otherwise nothing is written.
Run from ans_paper_2026_11/:  python3 scripts/apply_transitions_2026-11-26.py [--dry-run]
"""
import sys
from pathlib import Path

E = {}

E["introduction"] = [
# opening paragraph (author's new version, with plain-language explanations of the three processes)
(r"""A network describes who is connected to whom, but the processes through which these connections form are rarely observed directly. Understanding these processes is a central problem in network science, with applications in organizational communication, security intelligence and online platform governance \citep{borgatti2009network,newman2003structure}. Similar network structures can arise from different processes, including reciprocity, triadic closure and homophily \citep{snijders2010introduction,lusher2013exponential}. For example, a researcher studying collaboration among the partners of a corporate law firm \citep{lazega2001collegial} may wish to understand whether partners are more likely to collaborate when they work in the same office, practice the same area of law, or have collaborators in common. The challenge is to determine which of these explanations are supported by the observed network.""",
 r"""Researchers studying complex social systems often have data on the relationships among actors but limited knowledge of how these relationships formed. For example, understanding how friendships form in schools can inform efforts to reduce social isolation, and understanding how communication ties form within covert organizations can help researchers assess how these organizations operate. Understanding the processes of network formation is therefore a central problem in network science, with implications for both scientific research and policy \citep{borgatti2009network,newman2003structure}. The difficulty is that similar network structures can arise from different processes. People may return the ties they receive, as when two people follow each other (reciprocity), form ties with the contacts of their contacts (triadic closure), or form ties with others who resemble them in attributes such as gender or occupation (homophily) \citep{snijders2010introduction,lusher2013exponential}. Consider the collaboration network among the partners of a corporate law firm \citep{lazega2001collegial}. A researcher may wish to understand whether partners are more likely to collaborate when they work in the same office, practice the same area of law, or have collaborators in common. These questions correspond to homophily by office and by practice and to triadic closure, and the challenge is to determine which of these explanations the observed network supports."""),
("Exponential random graph models (ERGMs) are particularly useful",
 "Among them, exponential random graph models (ERGMs) are particularly useful"),
("The use of ERGMs presents two challenges.",
 "Using ERGMs in practice, however, presents two challenges."),
("Even with only 12 available terms and one term fixed in advance, there are",
 "The number of candidate specifications grows quickly: even with only 12 available terms and one term fixed in advance, there are"),
(r"Even the direction of an effect can be misread, as documented for geometrically weighted degree terms \citep{levy2016gwdegree}.",
 r"Even the direction of an effect can be misread. For geometrically weighted degree terms, which describe how evenly ties are spread across actors, applied studies have often read the sign of the coefficient the wrong way round \citep{levy2016gwdegree}."),
("The complete record of proposals, evaluations and revisions makes the specification process transparent",
 "In addition, the complete record of proposals, evaluations and revisions makes the specification process transparent"),
("The present article selects models by a goodness-of-fit test",
 "The present article, in contrast, selects models by a goodness-of-fit test"),
]

E["background"] = [
("These statistics represent different features of network formation. The edge count represents the baseline tendency to form ties, mutual dyads represent reciprocity, ties between actors with the same attribute value represent homophily, and edgewise shared-partner statistics represent triadic closure.",
 "These statistics represent different features of network formation. For example, the edge count represents the baseline tendency to form ties, the number of reciprocated pairs (mutual dyads) represents reciprocity, ties between actors with the same attribute value represent homophily, and counts of ties whose two actors have partners in common (edgewise shared partners) represent triadic closure."),
(r"Finding an appropriate specification is difficult. The normalizing constant",
 r"Finding an appropriate specification is difficult for several reasons. First, the normalizing constant"),
("For models in which every statistic depends on single dyads, maximum pseudolikelihood",
 "For models in which every statistic depends only on single pairs of actors (dyads), however, maximum pseudolikelihood"),
("Models with dependence between ties can be degenerate,",
 "Second, models with dependence between ties can be degenerate,"),
("Goodness of fit is typically assessed by simulating networks",
 "Assessing the fitted models raises further difficulties. Goodness of fit is typically assessed by simulating networks"),
("That order follows from the statistics of the fitted models. The substantive meaning of the attributes and the domain description are not used. Forge searches the same library",
 "That order follows from the statistics of the fitted models, and the substantive meaning of the attributes and the domain description are not used. Forge, in contrast, searches the same library"),
("Model selection is governed by fixed statistical rules, and the search procedure is frozen",
 "In Forge, model selection is governed by fixed statistical rules, and the search procedure is frozen"),
("They may favor explanations that sound plausible",
 "They may also favor explanations that sound plausible"),
]

E["framework"] = [
(r"The raw \texttt{triangle} term and $k$-star counts are excluded from the library.",
 r"Two further restrictions apply to the library. First, the raw \texttt{triangle} term and $k$-star counts are excluded."),
("Geometrically weighted terms with an estimated decay are left out as well.",
 "Second, geometrically weighted terms with an estimated decay are left out."),
("Exhaustively fitting this space is generally impractical. For the Kapferer network,",
 "Exhaustively fitting this space is generally impractical, and even on a small network many specifications fail. For the Kapferer network,"),
("Models containing dependence terms are fitted by stochastic approximation.",
 "Models containing dependence terms, in contrast, are fitted by stochastic approximation."),
("Explaining a fitted model as a whole also requires relating several effects",
 "Explaining a fitted model as a whole, however, also requires relating several effects"),
]

E["design"] = [
(r"An earlier specification by \citet{hunter2006inference} includes a curved closure term and a seniority attribute that are outside the present term library.",
 r"We do not use the earlier specification of \citet{hunter2006inference} as a reference, because it includes a curved closure term and a seniority attribute that are outside the present term library."),
]

E["results"] = [
("Forward selection achieved a precision of 1.00 and missed a third",
 "By comparison, forward selection achieved a precision of 1.00 but missed a third"),
("Random sampling, random local search and TPE recovered more of these effects",
 "Random sampling, random local search and TPE, in contrast, recovered more of these effects"),
("The six-term directed model remains the most difficult case,",
 "The six-term directed model, however, remains the most difficult case,"),
("On Lazega advice and Add Health community 3 the adequate models came from single runs",
 "On Lazega advice and Add Health community 3, by contrast, the adequate models came from single runs"),
("At temperature 0 the language model still varied between calls:",
 "Even at temperature 0, however, the language model varied between calls:"),
("The revisions decide which effects are retained.",
 "The revisions then decide which effects are retained."),
("Random revisions after the same proposals removed a term less often,",
 "By contrast, random revisions after the same proposals removed a term less often,"),
("On the test networks, whose descriptions carry information about the setting, the initial proposals often led directly to an adequate model. On the extended set",
 "By contrast, on the test networks, whose descriptions carry information about the setting, the initial proposals often led directly to an adequate model. On the extended set"),
("Statistical feedback corrected most of the misdirection:",
 "Statistical feedback, however, corrected most of the misdirection:"),
("The names affected the choice of effects in the first proposal.",
 "The names did, however, affect the choice of effects in the first proposal."),
("Forward selection reported a model with a single closure term in all five runs",
 "Forward selection, in contrast, reported a model with a single closure term in all five runs"),
]

if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    root = Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else Path("sections")
    bad, out = [], {}
    for name, pairs in E.items():
        p = root / f"{name}.tex"
        s = p.read_text()
        for old, new in pairs:
            n = s.count(old)
            if n != 1:
                bad.append(f"{name}: found {n}x: {old[:70]}")
                continue
            s = s.replace(old, new)
        out[p] = s
    if bad:
        print("NOT APPLIED, mismatches:\n" + "\n".join(bad)); sys.exit(1)
    if not dry:
        for p, s in out.items():
            p.write_text(s)
    print(("checked " if dry else "applied ") + str(sum(len(v) for v in E.values())) + " edits")
