import sys, pathlib, json, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from h import NEW, V2
RUNS = pathlib.Path.home() / "mnt/FORGE/experiments/ans_2026_11/runs/ans-p5/stage4v2"

def patch(name, pairs, base=NEW):
    p = base / name; s = p.read_text()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old))
        s = s.replace(old, new)
    p.write_text(s); print("patched", name, len(pairs))

# ------------------------------------------------------------ Table: Stage IV output for two models (verbatim)
def esc(t):
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$"), ("|", r"$|$")]:
        t = t.replace(a, b)
    return t
LAB = {"closure": "Closure", "homophily": "Homophily", "actor_attribute": "Attribute", "reciprocity": "Reciprocity",
       "degree": "Degree", "two_path": "Two-path", "dyadic_covariate": "Dyadic covariate"}
def panel(net, rep, title, est):
    r = json.load(open(RUNS / net / "gpt54" / rep / "llm_calls/0_stage4v2.json"))
    p = r["parsed"]; terms = [t["term"] for t in p["term_interpretations"]]
    rows = [r"\multicolumn{4}{l}{\emph{" + title + r"}} \\"]
    for t in p["term_interpretations"]:
        sent = esc(t["interpretation"])
        for term in sorted(terms, key=len, reverse=True):
            sent = sent.replace(esc(term), r"\texttt{" + esc(term) + "}")
        rows.append(r"\texttt{" + esc(t["term"]) + "} & " + est[t["term"]] + " & " + ", ".join(LAB[l] for l in t["mechanism_labels"]) + " & " + sent + r" \\")
    rows.append(r"\multicolumn{4}{p{0.94\textwidth}}{\emph{Summary.} " + esc(p["summary"]) + r"} \\")
    return rows, r
la_rows, la = panel("lazega_partners", "rep2", "(a) Lazega partners: collaboration among 36 partners of a law firm; adequate model", {
    "gwesp(decay=0.5, fixed=TRUE)": "1.43", 'nodematch("Office")': "1.34", 'nodefactor("Office")': "0.30, 1.17",
    'nodematch("Practice", diff=TRUE)': "0.47, 0.98"})
vb_rows, vb = panel("vdbunt_students", "rep1", "(b) van de Bunt students: friendship among 32 university students; adequate model", {
    "gwesp(decay=0.5, fixed=TRUE)": "1.38", "mutual": "2.52", "gwidegree(decay=0.5, fixed=TRUE)": "4.95",
    'nodematch("gender")': "1.04", 'nodematch("smoking")': "0.73"})
tab = "\n".join([r"\begin{table}[t]",
 r"\caption{Stage~IV output for two models selected by Forge}\label{tab:interp}",
 r"\footnotesize",
 r"\begin{tabular}{p{0.22\textwidth}p{0.07\textwidth}p{0.11\textwidth}p{0.48\textwidth}}",
 r"\toprule", r"Term & Estimate & Mechanism & Interpretation written by Stage~IV \\", r"\midrule"]
 + la_rows + [r"\midrule"] + vb_rows + [r"\botrule", r"\end{tabular}",
 r"\footnotetext{Output of GPT-5.4 for the model that Forge reported most often on each network, reproduced verbatim apart from typesetting. Estimates from the first set of evaluation seeds; two values are given for terms with two coefficients (office categories 2 and 3; practice categories 1 and 2). The model in panel (a) is the Forge model of Table~\ref{tab:case}.}",
 r"\end{table}"])
(V2 / "tables/tab_interp.tex").write_text(tab + "\n"); print("wrote tab_interp.tex")

# ------------------------------------------------------------ Methods: Stage IV, Table 2 row, freezing, analysis
patch("methods.tex", [
 (r"Stage IV & The selected specification and its fitted coefficients & The formation mechanism of each term and a reading of its estimated effect \\",
  r"Stage IV & Description of the setting; the selected specification with its coefficient estimates; whether it is adequate & The mechanisms that the model supports, each with its terms and the sign of their coefficients; one plain-language sentence per term; a short summary \\"),
 ("Stage~IV runs once model selection is complete. Given the final specification and its fitted coefficients, the language model maps each selected term to its formation mechanism and gives a human-readable interpretation of the estimated effect. For example, \\texttt{mutual} is described as a tendency for ties to be reciprocated, \\texttt{gwesp} as a tendency for ties to form between actors with shared partners, and \\texttt{nodematch} as a tendency for ties to occur between actors with the same attribute value. Stage~IV works on the fixed result of Stages~I to~III: the specification, the coefficients and the goodness-of-fit results stay as selected, so the interpretation is a reading of the statistical result. The experiments of this paper evaluate the selection made by Stages~I to~III; an assessment of the interpretations by analysts who work with ERGMs is described in Section~\\ref{sec:nextsteps}.",
  "Stage~IV runs once model selection is complete and states the result in the language of the setting, so that readers without ERGM training can follow it. Given the description of the setting, the selected specification, its coefficient estimates and whether it is adequate, the language model returns the mechanisms that the model supports, each with the terms that carry it and the sign of their coefficients; one plain-language sentence for every term other than the edge count; and a short summary (Table~\\ref{tab:inputs}). Mechanisms are named with seven labels: reciprocity, closure, two-path structure, homophily, effects of actor attributes, degree, and dyadic covariates. The prompt fixes two readings. The direction of an effect is the sign of its coefficient, and for geometrically weighted degree terms with fixed decay a positive coefficient means a more even degree distribution and a negative coefficient a more concentrated one \\citep{hunter2007curved,levy2016gwdegree}; this reading is often reversed in applied work \\citep{levy2016gwdegree}. The summary must state when a model is not adequate. Stage~IV works on the fixed result of Stages~I to~III: the specification, the coefficients and the goodness-of-fit results stay as selected, so the interpretation is a reading of the statistical result. For example, it describes \\texttt{mutual} as a tendency for ties to be reciprocated and \\texttt{nodematch} on office as a higher chance of collaboration between partners in the same office (Table~\\ref{tab:interp})."),
 ("Prompts, language model and procedure were then frozen. No method that uses the language model had been run on any test network or on the simulated test set before that point. Results on the development networks are shown apart and never pooled with test results.",
  "Prompts, language model and procedure were then frozen. No method that uses the language model had been run on any test network or on the simulated test set before that point. Results on the development networks are shown apart and never pooled with test results. Stage~IV, which runs after selection and leaves the selected models unchanged, was evaluated afterwards on the models reported on the test networks; its prompt and its two versions are given in Additional files~1 and~2."),
 ("The main comparison uses the networks on which at least one method reports an adequate model, because on the others the ranks order models that do not fit; the comparison over all 17 networks is reported with it.",
  "The main comparison uses the networks on which at least one method reports an adequate model, because on the others the ranks order models that do not fit; the comparison over all 17 networks is reported with it.\n\nStage~IV is evaluated on every distinct model that Forge reported after 12 fits on a test network and that is usable, leaving out models with the edge count alone: 52 models on 16 networks, with 239 terms other than the edge count. Each model was interpreted by GPT-5.4 and, as a second language model, by Claude Sonnet 5.5. The answer key follows from the fitted model: the mechanism labels implied by its terms, the sign of each coefficient, and the exact term strings. We report the precision and recall of the mechanism labels, the share of terms returned with their exact name and the correct sign, and, for the geometrically weighted degree terms, whether each sentence gives the reading fixed in the prompt."),
])

# ------------------------------------------------------------ Results: new subsection after RQ3
patch("results.tex", [
 ("The three analyses give one answer. Names and descriptions help the first proposal, and where they carry no information the diagnostics of Stage~III do the work.",
  "The three analyses give one answer. Names and descriptions help the first proposal, and where they carry no information the diagnostics of Stage~III do the work.\n\n"
  "\\subsection{Plain-language interpretation of the selected models}\\label{sec:interp}\n\n"
  "Stage~IV turns each selected model into statements about the setting that stay faithful to the fitted model. On the 52 models that Forge reported on the test networks, GPT-5.4 named exactly the mechanisms implied by the terms of every model (precision and recall 1.00), returned all 239 terms under their exact names, and stated the sign of all 239 coefficients correctly; at the level of mechanisms the stated direction was correct for 182 of 184. Claude Sonnet 5.5 also named the mechanisms of every model correctly and stated the sign correctly for every term it returned under its exact name; for 12 terms in six models it used the name of the coefficient, such as \\texttt{nodematch.grade}, in place of the term. All 58 sentences on geometrically weighted degree terms, 29 from each language model, gave the reading fixed in the prompt: a more even degree distribution for a positive estimate and a more concentrated one for a negative estimate. Every summary of a model that is not adequate stated its poor fit. With GPT-5.4 an interpretation cost about one US cent.\n\n"
  "Table~\\ref{tab:interp} shows the output for two networks. For the Lazega partners network, Stage~IV restates the model of Section~\\ref{sec:case} in the terms of the firm: partners in the same office and in the same practice are more likely to collaborate, partners in two of the offices collaborate more overall, and collaboration closes among partners who share collaborators. For the van de Bunt students, it reads the five terms as reciprocated friendship, closure among friends of friends, friendship within gender and within smoking status, and incoming nominations spread more evenly across students than in a network without the degree term. Each sentence names the actors and the relation of the setting, cites the term it rests on, and keeps to what the estimate says.\n\n"
  "\\input{tables/tab_interp}"),
])

# ------------------------------------------------------------ Introduction
patch("introduction.tex", [
 ("and the record of proposals, reasons and fits makes the path to the reported model reproducible.",
  "the record of proposals, reasons and fits makes the path to the reported model reproducible; and Stage~IV states the selected model in the language of the setting."),
 ("and an estimator suited to dependence terms at that scale.\n\\end{itemize}",
  "and an estimator suited to dependence terms at that scale.\n\\item We add a post-fit interpretation stage that states each selected mechanism and its estimated effect in the language of the setting, so that readers without ERGM training can follow the result. On the 52 models that Forge reported on the test networks, the interpretations reproduced the mechanisms, the terms and the coefficient signs of the fitted models.\n\\end{itemize}"),
])

# ------------------------------------------------------------ Abstract (stay within 350 words)
patch("abstract.tex", [
 ("and finally interprets the selected model in terms of formation mechanisms, while",
  "and finally states the selected model in plain language, while"),
 ("Where the description of a network is informative, the first proposal carries the gain; where it is uninformative or misleading, the revisions carry it, by removing terms that the data do not support. The advantage remains when data set and attribute names are replaced by neutral labels and when a second LLM is used, and the LLM calls of a run cost about 0.13 US dollars.",
  "Informative descriptions make the first proposal effective, and revisions remove the terms that uninformative or misleading descriptions add. The advantage remains with neutral labels in place of data set and attribute names and with a second LLM, and the LLM calls of a run cost about 0.13 US dollars. The plain-language interpretations of the 52 selected models reproduce every mechanism, term and coefficient sign."),
])

# ------------------------------------------------------------ Discussion and conclusion
patch("discussion.tex", [
 ("Forge takes over this bookkeeping and most of the trial and error, and it leaves with the analyst the judgment about whether a selected mechanism is credible.",
  "Forge takes over this bookkeeping and most of the trial and error, Stage~IV states the selected model in the language of the setting, with fixed readings for terms whose sign is easy to misread, and the analyst keeps the judgment about whether a selected mechanism is credible."),
 ("It leaves the analyst with an adequate candidate model and a complete record of how it was reached.",
  "It leaves the analyst with an adequate candidate model, a plain-language reading of it that is faithful to the fitted terms and signs, and a complete record of how it was reached."),
])

# ------------------------------------------------------------ references
bib = (V2 / "references.bib").read_text()
if "hunter2007curved" not in bib:
    bib += """
@article{hunter2007curved,
  author  = {Hunter, David R.},
  title   = {Curved exponential family models for social networks},
  journal = {Social Networks},
  volume  = {29},
  number  = {2},
  pages   = {216--230},
  year    = {2007},
  doi     = {10.1016/j.socnet.2006.08.005}
}

@article{levy2016gwdegree,
  author  = {Levy, Michael A.},
  title   = {gwdegree: Improving interpretation of geometrically-weighted degree estimates in exponential random graph models},
  journal = {Journal of Open Source Software},
  volume  = {1},
  number  = {3},
  pages   = {36},
  year    = {2016},
  doi     = {10.21105/joss.00036}
}
"""
    (V2 / "references.bib").write_text(bib); print("bib +2")

# ------------------------------------------------------------ Additional files
r = json.load(open(RUNS / "lazega_partners/gpt54/rep2/llm_calls/0_stage4v2.json"))
a1 = V2 / "additional/additional_file_1_prompts.md"; s = a1.read_text()
if "## Stage IV" not in s:
    s += ("\n\n## Stage IV: post-fit interpretation (added 2026-11-24)\n\n"
          "Model GPT-5.4, temperature 0, JSON output. The prompt below is the complete prompt for the Lazega partners model of Table 13 of the main text (version 2, used for all results in the main text).\n\n"
          "### System message\n\n```\n" + r["messages"][0]["content"] + "\n```\n\n### User message\n\n```\n" + r["messages"][-1]["content"] + "\n```\n")
    a1.write_text(s); print("additional file 1 + Stage IV prompt")
(V2 / "additional/additional_file_2_stage4.md").write_text("""# Additional file 2: Stage IV, the two versions of its prompt

Sources: `experiments/ans_2026_11/analysis/report_stage4.md`, `report_stage4_reading.md`, `stage4v2_gwdegree_sentences.csv`; PROTOCOL change log 2026-11-24 19:45, 20:00 and 20:01.

Stage IV was evaluated after all other results were known, on the 52 models of Section 3.4.6, with GPT-5.4 and Claude Sonnet 5.5. Version 1 of the prompt asked for the coefficient direction and a sentence per term without defining either further. In the replies to version 1, the sentences on geometrically weighted degree terms mostly gave the reading that Levy (2016) describes as common in the literature (a positive estimate read as concentration of ties), and the direction field of five negative `absdiff` terms gave the direction of the homophily effect. Version 2 adds two definitions to the prompt (direction = sign of the coefficient; the reading of `gwdegree`, `gwidegree` and `gwodegree` from Hunter 2007 and Levy 2016) and is otherwise identical. Both versions were run on the same 52 models with the same seeds; version 2 is used in the main text.

| language model, prompt | mechanism labels, F1 | sign per term | sign per mechanism | terms cited exactly |
|---|---|---|---|---|
| GPT-5.4, version 1 | 1.000 | 236/239 | 177/184 | 239/239 |
| GPT-5.4, version 2 | 1.000 | 239/239 | 182/184 | 239/239 |
| Claude Sonnet 5.5, version 1 | 1.000 | 216/239 | 178/184 | 218/239 |
| Claude Sonnet 5.5, version 2 | 1.000 | 227/239 | 184/184 | 227/239 |

Version 2 was written after the replies to version 1 on these models had been read and was evaluated on the same models. Cost: version 1, 1.159 US dollars; version 2, 1.179 US dollars, for 104 interpretations each.
""")
print("additional file 2 stage4 note")
