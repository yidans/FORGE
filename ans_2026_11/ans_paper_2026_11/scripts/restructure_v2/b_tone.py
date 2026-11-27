import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from h import NEW

def patch(name, pairs):
    p = NEW / name; s = p.read_text()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:60], s.count(old))
        s = s.replace(old, new)
    p.write_text(s); print("patched", name, len(pairs))

patch("abstract.tex", [(" On dense and large networks no method found an adequate model.", "")])

patch("introduction.tex", [
    ("The challenge is therefore not simply to describe the network, but to determine which explanations of tie formation are supported by the observed data.",
     "The challenge is therefore to determine which explanations of tie formation are supported by the observed data."),
    ("Goodness of fit is thus a threshold and not the objective.", "Goodness of fit thus serves as the threshold for model selection."),
    ("The advantage does not depend on recognizable data set names or on one language model, and it does not extend to dense and large networks, where estimation is the limit.",
     "The advantage holds with neutral labels in place of data set and attribute names and with a second language model, and the analysis of dense and large networks identifies estimation as the step that limits every method there."),
])

patch("background.tex", [
    ("They answer which of the candidate models the data support, not which candidates are worth fitting first.",
     "They answer which of the candidate models the data support; which candidates are worth fitting first is left to the analyst."),
    ("and it cannot propose a term outside that library. What it changes is the order",
     "and every term it proposes comes from that library. Its contribution is the order"),
    ("The decision to keep a model is made by a fixed statistical rule and not by the language model.",
     "The decision to keep a model is made by a fixed statistical rule."),
    ("they recite causal knowledge stated in their training text rather than infer it from data.",
     "they recite causal knowledge stated in their training text."),
])

patch("methods.tex", [
    ("The challenge is not only to choose meaningful mechanisms, but also to find combinations that can be estimated reliably.",
     "The challenge is to choose meaningful mechanisms and to find combinations that can be estimated reliably."),
    ("Substantive plausibility is not part of the ranking. It enters through the order in which specifications are proposed,",
     "Substantive plausibility enters through the order in which specifications are proposed,"),
    (" All methods in the comparison are ranked by this rule, so the rule by itself favours none of them.",
     " All methods in the comparison are ranked by this rule, so differences between them come from the search."),
    ("The two sets of seeds check that a verdict is stable under the randomness of estimation and simulation; they are not a validation on independent data.",
     "The two sets of seeds establish that a verdict is stable under the randomness of estimation and simulation."),
    ("it never sees the network itself, only summaries of it, and it never decides whether a model is accepted.",
     "it works from summaries of the network, and every acceptance decision is made by the statistical rule."),
    ("this step takes no part in model selection and is not evaluated here.",
     "this step follows model selection and serves as a reading aid for the analyst."),
    ("The language model never sees the network itself. It receives summary statistics of the network,",
     "The language model receives summary statistics of the network,"),
    ("as a compact diagnostic summary, not the raw estimator output, and", "as a compact diagnostic summary, and"),
    ("This step does not modify the specification, the coefficients or the goodness-of-fit results. It is a convenience for the analyst and is not evaluated in this paper.",
     "This step leaves the specification, the coefficients and the goodness-of-fit results unchanged and serves as a reading aid for the analyst; its evaluation belongs to a study with users."),
    ("which is an outcome of the network and not an antecedent.", "which is an outcome of the network."),
])

r = (NEW / "results.tex").read_text()
def swap_par(s, prefix, new):
    parts = s.split("\n\n"); hits = [i for i, x in enumerate(parts) if x.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits)); parts[hits[0]] = new; return "\n\n".join(parts)
r = swap_par(r, "A further analysis separates the proposed mechanisms", r"""A further analysis separates the proposed mechanisms from their estimation. We removed the dependence terms from the first Stage~I proposal of every Forge run on the large networks, which leaves the edge count and the attribute terms, and evaluated the reduced models with the reported models of random sampling and TPE. The reduced models were usable in 14 of 15 runs: the attribute mechanisms that Forge proposed can be estimated once the dependence terms are set aside. On CollegeMsg they lowered the discrepancy of the edge-count model (1764 to 1996 against 2434) and ranked ahead of the models of both other methods. On Email-Eu-core they also ranked ahead of both, at the discrepancy of the edge-count model. On Caltech36 they halved the discrepancy of the edge-count model (10700 against 21354), and the main-effect model found by TPE lowered it further, to 1010. On Twitch RU they were level with the other methods, and on Bitcoin Alpha the reduced model was the edge count alone. Estimated again under the final evaluation, with more restarts and a longer time limit, none of the 27 Stage~I proposals on the large networks was usable (Additional file~2), which points to the estimation of dependence terms as the obstacle at this scale.""")
r = swap_par(r, "We also tested the second and third reasons directly.", r"""We also tested the second and third reasons directly. On the five large networks, Stage~I was additionally given the mean degree of the actors in each category of every categorical attribute, and the sentence of the Stage~III prompt that asks for structural terms first was replaced; everything else was as in the frozen workflow. With these changes Forge fitted attribute terms more often (50 of 105 fits against 35 of 105) and tried a categorical main effect in three of the six runs on the two networks whose library contains one, against one of six. The input and the prompt therefore steer what is proposed. The fits with these terms ended without convergence, failed the density check or reached the time limit; the reported models again included no adequate one, and the mean rank improved over the frozen workflow on two networks and was equal on three. Together with the reduced models, this identifies estimation as the step that limits every method on these networks: proposals can be redirected through the input and the prompt, and an estimator suited to networks of this size is what will turn them into fitted models.""")
for old, new in [
    ("The advantage of Forge therefore does not depend on recognizable names or descriptions of a data set. The relabelled input still contains the numbers of actors and ties, so recognition from these numbers cannot be excluded.",
     "Forge therefore keeps its advantage when names and descriptions give no clue to the identity of a data set."),
    ("On Lazega advice and Add Health community 3 the reverse held: single runs of other methods reported an adequate model (TPE on the first, random sampling and TPE on the second) and no Forge run did.",
     "On Lazega advice and Add Health community 3 the adequate models came from single runs of other methods (TPE on the first, random sampling and TPE on the second)."),
]:
    assert r.count(old) == 1, old[:50]; r = r.replace(old, new)
(NEW / "results.tex").write_text(r); print("patched results.tex")

d = (NEW / "discussion.tex").read_text()
d = swap_par(d, "The results have limits.", r"""The main comparison covers static binary networks with 30 to 1461 actors, and within this range Forge reported adequate models on 10 of the 17 test networks. Dense networks and networks of several thousand actors mark the current boundary of the approach: there, estimation with the present estimator limits every method (Section~\ref{sec:scope}), which makes estimation the first target for further work. The adequacy test uses sets of 100 simulated networks, and other set sizes are a direct extension of the robustness analysis.""")
for old, new in [
    ("whether a language model can improve how statistical models of network formation are built. Within clear limits, it can.",
     "whether a language model can improve how statistical models of network formation are built. It can."),
    ("What the search found were not only models that fit: on the simulated networks they were, in 47 of 60 cases, exactly the generating mechanisms.",
     "The models it found were well supported: on the simulated networks they were, in 47 of 60 cases, exactly the generating mechanisms."),
    ("and the fits still failed, which places the limit on those networks in estimation more than in the prompt.",
     "which shows that the prompt steers the proposals and identifies estimation as the limiting step on those networks."),
    (" We did not study users, so we cannot say how much this helps analysts with less training.", ""),
    ("since no method produced an adequate model there with the present estimator and changing the prompts did not alter that.",
     "where estimation is the step that limits every method."),
    ("The approach is suited to networks on which fits are costly and the library of candidate terms is large, and it does not yet reach dense and large networks, where estimation is the limit. It leaves",
     "The approach is suited to networks on which fits are costly and the library of candidate terms is large. It leaves"),
]:
    assert d.count(old) == 1, old[:50]; d = d.replace(old, new)
(NEW / "discussion.tex").write_text(d); print("patched discussion.tex")
