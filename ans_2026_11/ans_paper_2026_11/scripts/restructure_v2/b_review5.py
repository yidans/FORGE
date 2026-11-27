import pathlib
R = pathlib.Path(__file__).resolve().parents[2]; S = R / "sections"
def patch(f, pairs, base=S):
    p = base / f; s = p.read_text()
    for o, n in pairs:
        assert s.count(o) == 1, (f, o[:70], s.count(o)); s = s.replace(o, n)
    p.write_text(s); print("patched", f, len(pairs))
def par(f, start, new):
    p = S / f; s = p.read_text(); i = s.index(start); j = s.find("\n\n", i); j = len(s) if j < 0 else j
    p.write_text(s[:i] + new + s[j:]); print("paragraph replaced in", f)

# 1. Abstract: both language models, what the reading score measures, the vocabulary check
patch("abstract.tex", [("On 311 fitted models not used to develop the interpretation step, the explanations by GPT-5.4 state the coefficient signs correctly for 98.9\\% of 1,004 terms and follow the standard statistical reading for 99.3\\%.",
  "On 311 fitted models not used during prompt development, GPT-5.4 and Claude Sonnet 5.5 assign the correct standard statistical reading to 99.3\\% and 99.8\\% of 1,004 model terms, and for each LLM 310 of 311 plain-language summaries contain none of the predefined statistical vocabulary.")])

# 2. Contribution 3: same measure, named precisely
patch("introduction.tex", [("On 311 fitted models that were not used to develop this step, the interpretations by GPT-5.4 state the coefficient signs correctly for 98.9\\% of 1,004 terms and follow the standard statistical reading for 99.3\\%.",
  "On 311 fitted models that were not used to develop this step, GPT-5.4 and Claude Sonnet 5.5 assign the correct standard reading to 99.3\\% and 99.8\\% of 1,004 terms, and the plain summaries pass a check for statistical vocabulary in 310 of 311 cases.")])

# 3. Design: names of the two sets; same networks; what the reading score checks
par("design.tex", r"\paragraph{Interpretations.}", r"""\paragraph{Interpretations.} Stage~IV is evaluated on two sets of fitted models from the 17 test networks. The \emph{previously evaluated Forge models} are every distinct model that Forge reported after 12 fits on a test network and that is usable, leaving out models with the edge count alone: 52 models on 16 networks, with 239 terms other than the edge count. The earlier versions of the prompt were run on these models, so results on them are an evaluation after iteration. The \emph{independent models} are the 311 distinct usable models that the five comparison methods reported on the same test networks and that Forge did not report, with 1,004 terms other than the edge count; no version of Stage~IV had seen them. They are new fitted models on networks that the study already uses. Every model was interpreted by GPT-5.4 and by Claude Sonnet 5.5. The answer key follows from the fitted model and the reading table: the mechanism labels implied by the terms, the sign of each coefficient, the exact term strings, and the row of the reading table that the type of term, the number of categories and the sign determine. The reading score compares the row that the output names with this row; it checks that Stage~IV assigns the correct standard reading to the term, and the wording of each sentence is shown in Tables~\ref{tab:interp} and~\ref{tab:readings}. Fixed keyword lists screen each output for causal wording, claims of statistical significance and attributes that the model does not use, and check that the plain summary contains none of the listed statistical vocabulary and that a model which is not adequate is described as such. The unit of the sign score is the term: a term with several coefficients, such as a main effect with one coefficient per category, is scored as positive when all its coefficients are positive, negative when all are negative and mixed otherwise.""")

# 4. Results 5.4: names of the sets, 'assign the correct reading'
patch("results.tex", [
 ("On the 311 independent models, which no version of the prompt had seen, GPT-5.4 named the mechanisms with an F1 of 0.999, stated the sign correctly for 993 of 1,004 terms and followed the right row of the reading table for 997 (99.3\\%); Claude Sonnet 5.5 stated the sign correctly and followed the right row for 1,002 (99.8\\%).",
  "On the 311 independent models, which no version of the prompt had seen, GPT-5.4 named the mechanisms with an F1 of 0.999, stated the sign correctly for 993 of 1,004 terms and assigned the correct standard reading to 997 (99.3\\%); Claude Sonnet 5.5 stated the sign correctly and assigned the correct reading for 1,002 (99.8\\%)."),
 ("and 310 of 311 plain summaries from each language model used none of the listed statistical vocabulary.",
  "and 310 of 311 plain summaries from each language model passed the check for statistical vocabulary."),
 ("On the 52 test models both language models scored 239 of 239 terms on labels, signs and reading rows.",
  "On the 52 previously evaluated Forge models both language models scored 239 of 239 terms on labels, signs and readings."),
 ("Table~\\ref{tab:readings} shows, with sentences taken verbatim from the independent set, how Stage~IV reads terms whose meaning is easy to get wrong.",
  "Table~\\ref{tab:readings} shows, with sentences taken verbatim from the independent models, how Stage~IV reads terms whose meaning is easy to get wrong."),
])

# 5. Results 5.2: the 13 observed networks
patch("results.tex", [("After 7 fits the counts were 33 for Forge and 8 to 22 for the others.",
  "After 7 fits the counts were 33 for Forge and 8 to 22 for the others. On the 13 observed networks alone, leaving out the four Faux networks, 28 of 65 Forge runs reported an adequate model after 12 fits, against 9 to 19 of 65 for the other methods.")])

# 6. Neutral labels: what the drop in overlap reflects
patch("results.tex", [("The names matter most at the start. The overlap of the first proposal with the reference fell from 0.53 to 0.44 (0.43 with new seeds), on all five networks.",
  "The names matter most at the start. The overlap of the first proposal with the reference fell from 0.53 to 0.44 (0.43 with new seeds), on all five networks. With neutral labels the language model can no longer connect an attribute such as office or grade to a mechanism by its meaning and has only the attribute summaries to go on, so its first proposals match the published and generating models less often; the revisions then work from the data.")])

# 7. Local optima: scope of the statement
patch("results.tex", [("\\paragraph{Local optima.} The rule that a change must improve the model does not trap the search. For two development networks every specification was evaluated.",
  "\\paragraph{Local optima.} On the two development networks where every specification was evaluated, the rule that a change must improve the model did not trap the search.")])

# 8. Applications: cross-domain reading instead of repeating the table
par("results.tex", "The same workflow returns models that speak", r"""The same workflow returns models that speak to the questions of each field (Table~\ref{tab:apps}). Two patterns recur across settings. Closure appears in every Forge run on all six networks with an adequate model or near one, so that ties are more likely among actors who already share partners, and homophily on the attribute that organizes the setting (office, group, institution, gender and smoking status, organization type) appears in every run as well. The settings differ in what comes next: activity differences by office in the law firm, publication counts among the political scientists, reciprocity in the student and policy networks, and a more even spread of ties in the covert organization and among the political scientists. The organizational e-mail networks mark the boundary of the current approach (Section~\ref{sec:scope}). Each row describes models selected on one network and is a set of candidate mechanisms for analysts of that field to examine on further data (Section~\ref{sec:exploration}).""")

# 9. Discussion and conclusion: Forge does not always return an adequate model
patch("discussion.tex", [
 ("Forge is a tool for exploration. Its output is a specification that is adequate by a stated test and best supported among the models tried, together with the full record of those models:",
  "Forge is a tool for exploration. Its output is the best-ranked specification among the models tried, adequate by a stated test when any model tried passes it and marked as not adequate otherwise, together with the full record of those models:"),
 ("It leaves the analyst with an adequate candidate model, a plain-language reading of it that is faithful to the fitted terms and signs, and a complete record of how it was reached.",
  "It leaves the analyst with the best-ranked candidate model, adequate in 39 of 85 runs on the test networks, a plain-language reading of it that keeps the fitted terms and signs, and a complete record of how it was reached."),
])
# 10. Future work: category labels for plainer summaries
patch("discussion.tex", [("The fourth is evaluation by users:", "Third, the plain summaries name categories by their codes when the data carry no labels for them (``office category 2''); a codebook with the meaning of each category would let Stage~IV name them in the vocabulary of the setting. The fourth is evaluation by users:")])

# 11. Table 13 row names
patch("tab_stage4.tex", [("Test & GPT-5.4 & 52", "Forge, earlier & GPT-5.4 & 52"),
  ("Independent: models reported by the comparison methods on the test networks and never seen by any version of Stage~IV. Test: the Forge models of the test networks, on which earlier versions of the prompt were run (evaluation after iteration).",
   "Independent: models reported by the comparison methods on the test networks and never seen by any version of Stage~IV. Forge, earlier: the previously evaluated Forge models of the test networks, on which earlier versions of the prompt were run (evaluation after iteration)."),
  ("Reading row: terms whose reading follows the row of the reading table that the type of term, the number of categories and the sign determine.",
   "Reading: terms to which the output assigns the row of the reading table that the type of term, the number of categories and the sign determine."),
  ("& Sign & Reading row & Fit note", "& Sign & Reading & Fit note")], base=R / "tables")
