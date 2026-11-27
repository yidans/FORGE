#!/usr/bin/env python3
"""Stage IV v3 (final version of the post-fit interpretation step).  PROTOCOL change log 2026-11-24, entry "Stage IV v3".

  run_stage4_v3.py --set dev  --dry-run [--show-prompt N]   list the cases / print one prompt, no call
  run_stage4_v3.py --set dev  --trial                        5 calls (first model of the first 3 development networks
                                                             with GPT-5.4, of the first 2 with Sonnet 5.5)
  run_stage4_v3.py --set dev  --all                          every development case, both language models
  run_stage4_v3.py --set test --all                          the 52 test models of v1/v2 (evaluation after iteration)
  run_stage4_v3.py --set val  --all                          models reported by the five comparison methods on the test
                                                             networks that are not among Forge's (independent validation)

Sets `test` and `val` refuse to run until FROZEN is True.  The prompt is written and adjusted on the development
networks only (set `dev`, tag stage4v3dev_<ITERATION>); every adjustment gets a new ITERATION and a PROTOCOL entry.

Two layers of output: (a) one technical reading per term, with a reading code from the table of standard readings;
(b) a plain-language summary without term names or statistical vocabulary.  Input adds the coding of every attribute
used by the model.  Nothing is fitted and Stages I-III are not rerun.  Scoring: report_stage4_v3.py.
"""
from __future__ import annotations

import argparse
import ast
import itertools
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import report as R  # noqa: E402
import run_stage4 as S  # noqa: E402
from analyze import reported  # noqa: E402

ITERATION = "i3"      # development iteration of the prompt
FROZEN = True         # frozen 2026-11-24 23:43 PST (PROTOCOL entry "Stage IV v3 冻结"); nothing below is edited afterwards
SEED_OFFSET = 430000
CAP_USD = {"dev": "3", "test": "6", "val": "25"}
RUNS = fe.EXP / "runs" / fe.CONFIG["protocol_id"]


def tag_of(which: str) -> str:
    return {"dev": f"stage4v3dev_{ITERATION}", "test": "stage4v3", "val": "stage4v3val"}[which]


# ---------------------------------------------------------------------------------------------------------------
# Table of standard readings (in the prompt; PROTOCOL entry "Stage IV v3", point 2).  Codes in [brackets].
# ---------------------------------------------------------------------------------------------------------------
READING_TABLE = """Standard readings by type of term. Every reading is conditional: it compares two otherwise identical situations, with the rest of the network and the other terms held fixed. "More likely" always refers to a tie between the actors concerned. Use the row that matches the term and its sign, and put the code in [brackets] into "reading".

mutual (directed networks)
  Counts pairs with a tie in both directions.
  Positive: a tie from i to j is more likely when j already has a tie to i [reverse_tie_raises]. Negative: less likely [reverse_tie_lowers].
  This is a statement about the chance of one tie given the opposite tie. It is not a statement about how many reciprocated pairs the network has.

nodematch("A"), default form (one coefficient)
  Counts ties between two actors with the same value of A, whatever that value is.
  Positive: a tie is more likely between two actors with the same value of A than between two actors with different values. Negative: less likely.
  A has more than two categories: [same_category_raises] / [same_category_lowers].
  A has exactly two categories (for example 0 and 1): pairs in which both actors have the first value and pairs in which both have the second value count equally as matches. The coefficient is not about the category coded 1 alone; say that both kinds of matching pair are covered [same_value_both_categories_raises] / [same_value_both_categories_lowers].

nodematch("A", diff=TRUE) (one coefficient per category)
  Each coefficient counts ties between two actors who are both in that category.
  Positive: a tie between two actors of that category is more likely than a tie between actors of different categories. Negative: less likely. Name the categories.
  All positive [within_category_raises]; all negative [within_category_lowers]; both signs [within_category_mixed].

nodemix("A") (one coefficient per pairing of categories, except the reference pairing)
  Positive: ties in that pairing are more likely than ties in the reference pairing. Negative: less likely. Name the pairings and the reference.
  All positive [pairing_raises]; all negative [pairing_lowers]; both signs [pairing_mixed].

nodefactor("A"), nodeifactor("A"), nodeofactor("A") (one coefficient per category, except the reference category)
  Counts how often an actor of that category is at an end of a tie (nodeifactor: receives a tie; nodeofactor: sends a tie).
  Positive: actors of that category have more ties (nodeifactor: receive more; nodeofactor: send more) than actors of the reference category. Negative: fewer. It says nothing about whom they are tied to. Name the categories and the reference.
  nodefactor [category_more_ties] / [category_fewer_ties] / [category_mixed]; nodeifactor [category_receives_more] / [category_receives_fewer] / [category_receives_mixed]; nodeofactor [category_sends_more] / [category_sends_fewer] / [category_sends_mixed].

nodecov("A"), nodeicov("A"), nodeocov("A") (numeric attribute)
  Counts the sum of A over the two ends of each tie (nodeicov: the receiver's value; nodeocov: the sender's value).
  Positive: actors with higher A have more ties (nodeicov: receive more; nodeocov: send more). Negative: fewer.
  nodecov [higher_value_more_ties] / [higher_value_fewer_ties]; nodeicov [higher_value_receives_more] / [higher_value_receives_fewer]; nodeocov [higher_value_sends_more] / [higher_value_sends_fewer].

absdiff("A") (numeric attribute)
  Counts the absolute difference in A between the two ends of each tie.
  Negative: a tie is less likely the more the two actors differ in A, that is, actors with similar values are more likely to be tied [larger_difference_lowers]. Positive: a tie is more likely the more they differ [larger_difference_raises].

edgecov("R") (another relation or pair-level measure R)
  Positive: a tie is more likely for a pair that has R, or a higher value of R [pair_measure_raises]. Negative: less likely [pair_measure_lowers].

gwesp(...) and dgwesp(..., type=...) (decay fixed)
  Counts, for each tie, the partners its two ends have in common, each additional shared partner counting less.
  Positive: a tie is more likely between two actors who have partners in common [shared_partners_raise_tie]. Negative: less likely [shared_partners_lower_tie].
  In a directed network the shared partner k of a tie from i to j is, for gwesp or type "OTP": i->k->j; type "ITP": j->k->i; type "OSP": i->k and j->k; type "ISP": k->i and k->j. Say which one applies.

gwdsp(...) (decay fixed)
  Counts, for each pair of actors, tied or not, the partners they have in common (directed: k with i->k->j).
  Positive: pairs tend to have partners in common whether or not they are tied to each other [pairs_share_more_partners]. Negative: pairs tend to have fewer partners in common [pairs_share_fewer_partners]. A negative value next to a positive gwesp or dgwesp means that shared partners are found mainly between actors who are themselves tied.

twopath
  Counts paths of two steps (i-k-j; directed: i->k->j).
  Positive: more two-step paths [more_two_step_paths]. Negative: fewer [fewer_two_step_paths].

ttriple, ctriple (directed networks)
  ttriple counts i->j, j->k, i->k. ctriple counts i->j, j->k, k->i.
  Positive: more such triples. Negative: fewer. ttriple [more_transitive_triples] / [fewer_transitive_triples]; ctriple [more_cyclic_triples] / [fewer_cyclic_triples].

gwdegree(...), gwidegree(...), gwodegree(...) (decay fixed)
  Positive: ties are spread more evenly over actors; an additional tie is more likely to go to an actor with few ties than to one with many. Negative: ties are more concentrated on actors that already have many (Hunter 2007; Levy 2016). gwidegree is about ties received, gwodegree about ties sent.
  gwdegree [ties_more_even] / [ties_more_concentrated]; gwidegree [received_more_even] / [received_more_concentrated]; gwodegree [sent_more_even] / [sent_more_concentrated].

isolates; degree(k), idegree(k), odegree(k)
  isolates counts actors with no tie at all; degree(k) actors with exactly k ties; idegree(k) actors who receive exactly k; odegree(k) actors who send exactly k.
  Positive: more such actors than the other terms alone would give. Negative: fewer.
  isolates [more_isolated_actors] / [fewer_isolated_actors]; degree, idegree, odegree [more_actors_with_k] / [fewer_actors_with_k] / [actors_with_k_mixed]."""

# family -> (code if all coefficients positive, if all negative, if both signs)
READING_CODES = {
    "mutual": ("reverse_tie_raises", "reverse_tie_lowers", None),
    "nodematch": ("same_category_raises", "same_category_lowers", None),
    "nodematch:binary": ("same_value_both_categories_raises", "same_value_both_categories_lowers", None),
    "nodematch:diff": ("within_category_raises", "within_category_lowers", "within_category_mixed"),
    "nodemix": ("pairing_raises", "pairing_lowers", "pairing_mixed"),
    "nodefactor": ("category_more_ties", "category_fewer_ties", "category_mixed"),
    "nodeifactor": ("category_receives_more", "category_receives_fewer", "category_receives_mixed"),
    "nodeofactor": ("category_sends_more", "category_sends_fewer", "category_sends_mixed"),
    "nodecov": ("higher_value_more_ties", "higher_value_fewer_ties", None),
    "nodeicov": ("higher_value_receives_more", "higher_value_receives_fewer", None),
    "nodeocov": ("higher_value_sends_more", "higher_value_sends_fewer", None),
    "absdiff": ("larger_difference_raises", "larger_difference_lowers", None),
    "edgecov": ("pair_measure_raises", "pair_measure_lowers", None),
    "gwesp": ("shared_partners_raise_tie", "shared_partners_lower_tie", None),
    "dgwesp": ("shared_partners_raise_tie", "shared_partners_lower_tie", None),
    "gwdsp": ("pairs_share_more_partners", "pairs_share_fewer_partners", None),
    "twopath": ("more_two_step_paths", "fewer_two_step_paths", None),
    "ttriple": ("more_transitive_triples", "fewer_transitive_triples", None),
    "ctriple": ("more_cyclic_triples", "fewer_cyclic_triples", None),
    "gwdegree": ("ties_more_even", "ties_more_concentrated", None),
    "gwidegree": ("received_more_even", "received_more_concentrated", None),
    "gwodegree": ("sent_more_even", "sent_more_concentrated", None),
    "isolates": ("more_isolated_actors", "fewer_isolated_actors", None),
    "degree": ("more_actors_with_k", "fewer_actors_with_k", "actors_with_k_mixed"),
    "idegree": ("more_actors_with_k", "fewer_actors_with_k", "actors_with_k_mixed"),
    "odegree": ("more_actors_with_k", "fewer_actors_with_k", "actors_with_k_mixed"),
}

# Words that must not appear in the plain summary (shown in the prompt; the patterns are in report_stage4_v3.py).
BANNED_WORDS = ("ERGM, exponential random graph, GOF, goodness of fit, closure, homophily, coefficient, estimate, "
                "parameter, statistic, statistical, significant, odds, log-odds, conditional, dyad, triad, transitive, "
                "degree, geometrically weighted, two-path, isolates, decay, covariate, term, node, edge, vertex, "
                "and every term name (nodematch, gwesp and so on)")


# ---------------------------------------------------------------------------------------------------------------
# Cases
# ---------------------------------------------------------------------------------------------------------------
def coding_of(network: str) -> dict:
    ctx = json.loads((fe.EXP / "data" / "contexts" / f"{network}.json").read_text())
    a = ctx["attributes"]
    a = ast.literal_eval(a) if isinstance(a, str) else a
    return {"node": a.get("node") or {}, "dyadic": a.get("dyadic") or {},
            "all_names": list(a.get("usable_node_covariates") or []) + list(a.get("usable_edge_covariates") or [])}


def attr_of(term: str) -> str | None:
    return term.split('"')[1] if '"' in term and S.family(term) not in ("dgwesp", "dgwdsp") else None


def variant(term: str, coding: dict) -> str:
    """Row of READING_CODES for a term."""
    fam = S.family(term)
    if fam == "nodematch":
        if "diff=TRUE" in term.replace(" ", ""):
            return "nodematch:diff"
        return "nodematch:binary" if (coding["node"].get(attr_of(term)) or {}).get("level_count") == 2 else "nodematch"
    return fam


def expected_reading(term: str, direction: str, coding: dict) -> str:
    up, down, both = READING_CODES[variant(term, coding)]
    return {"increase": up, "decrease": down, "mixed": both}[direction]


def build_cases(nets: list[str], methods: list[str], exclude: set, batch_of) -> list[dict]:
    """Reported models after 12 fits, usable under S_eval-L, once per distinct model per network, not edges-only."""
    rep = R.Report("long")
    cases = []
    for net in nets:
        ctx = json.loads((fe.EXP / "data" / "contexts" / f"{net}.json").read_text())
        seen: dict[str, dict] = {}
        for m in methods:
            for i, steps in enumerate(R.load_runs(net, m), 1):
                model = reported(steps, S.B_MAIN)
                if model is not None:
                    seen.setdefault(model["spec_hash"], {"model": model, "method": m, "rep": i, "found_by": []})["found_by"].append(f"{m}:{i}")
        for h, g in seen.items():
            v = rep.view(net, g["model"])
            terms = list(g["model"]["terms"])
            if not v or not v["eligible"] or not [t for t in terms if t != "edges"] or (net, h) in exclude:
                continue
            coefs = {k: float(x) for k, x in rep.long[(net, h)]["s1"]["coefficients"].items()}
            cases.append({"index": len(cases), "network": net, "batch": batch_of(net), "spec_hash": h, "method": g["method"],
                          "rep": g["rep"], "found_by": g["found_by"], "terms": terms, "coefficients": coefs,
                          "directed": bool(ctx["basic"]["directed"]), "adequate": bool(v["adequate"]), "gof_max_abs_z": v["q"],
                          "domain_description": ctx["domain_description"]})
    for c in cases:
        c["reference"] = S.reference(c["terms"], c["coefficients"])
    return cases


def load_set(which: str) -> list[dict]:
    batch2 = json.loads((fe.EXP / "data" / "batch2_networks.json").read_text())["networks"]
    if which == "dev":
        cases = build_cases(R.DEV, [R.FORGE], set(), lambda n: 0)
    elif which == "test":
        cases = S.load_cases()                       # exactly the 52 models of v1 and v2
        for c in cases:
            c["method"] = R.FORGE
    else:
        forge = {(c["network"], c["spec_hash"]) for c in S.load_cases()}
        cases = build_cases(R.TEST + batch2, R.BASELINES, forge, lambda n: 2 if n in batch2 else 1)
    for c in cases:
        coding = coding_of(c["network"])
        for t, v in c["reference"]["terms"].items():
            v["reading"] = expected_reading(t, v["direction"], coding)
            v["variant"] = variant(t, coding)
    return cases


# ---------------------------------------------------------------------------------------------------------------
# Prompt
# ---------------------------------------------------------------------------------------------------------------
def describe_attribute(name: str, coding: dict) -> str:
    if name in coding["node"]:
        a = coding["node"][name]
        if a.get("type") == "categorical":
            levels = sorted(a["levels"], key=lambda l: str(l["level"]))
            k = a["level_count"]
            return (f'{name}: categorical, {k} categories{" (two categories only)" if k == 2 else ""}: '
                    + ", ".join(f'"{l["level"]}" ({l["count"]} actors)' for l in levels))
        return f'{name}: numeric, minimum {a.get("min")}, median {a.get("median")}, maximum {a.get("max")}'
    if name in coding["dyadic"]:
        d = coding["dyadic"][name]
        return f'{name}: {d.get("type", "pair-level measure")} ({d.get("description", "no description")}); present for {d.get("covariate_ties")} pairs'
    return f"{name}: coding not available"


def term_note(term: str, names: list[str], coding: dict, directed: bool) -> str:
    """What the coefficients of a multi-category term stand for, derived from the coding and the coefficient names."""
    fam, attr = S.family(term), attr_of(term)
    levels = [str(l["level"]) for l in (coding["node"].get(attr) or {}).get("levels", [])] if attr else []
    if fam in ("nodefactor", "nodeifactor", "nodeofactor") and levels:
        shown = [n.split(f"{fam}.{attr}.", 1)[1] for n in names]
        ref = [l for l in sorted(levels) if l not in shown]
        return f" [categories with a coefficient: {', '.join(shown)}; reference category without a coefficient: {', '.join(ref) or 'not identified'}]"
    if fam == "nodematch" and "diff=TRUE" in term.replace(" ", ""):
        return f" [one coefficient per category: {', '.join(n.split(f'nodematch.{attr}.', 1)[1] for n in names)}]"
    if fam == "nodematch" and levels:
        return f" [one coefficient for a match on any of the {len(levels)} categories]"
    if fam == "nodemix" and levels:
        shown = [n.split(f"mix.{attr}.", 1)[1] for n in names]
        lv = sorted(levels)
        pairs = [f"{a}.{b}" for a, b in (itertools.product(lv, lv) if directed else itertools.combinations_with_replacement(lv, 2))]
        ref = [p for p in pairs if p not in shown]
        return f" [pairings with a coefficient: {', '.join(shown)}; reference pairing without a coefficient: {', '.join(ref) if 0 < len(ref) < len(pairs) else 'the pairing not listed'}]"
    return ""


def build_messages(case: dict) -> list[dict]:
    coding = coding_of(case["network"])
    cmap = S.coefficient_map(case["terms"], list(case["coefficients"]))
    term_lines = "\n".join(f"- {t}: " + "; ".join(f"{n} = {case['coefficients'][n]:.4f}" for n in cmap[t])
                           + term_note(t, cmap[t], coding, case["directed"]) for t in case["terms"])
    used = list(dict.fromkeys(a for a in map(attr_of, case["terms"]) if a))
    attr_lines = "\n".join(f"- {describe_attribute(a, coding)}" for a in used) or "- (no attribute is used by these terms)"
    labels = "\n".join(f"- {label}: {', '.join(fams)}" for label, fams in S.LABELS.items())
    system = ("You are Forge Stage IV, the step that explains a fitted exponential random graph model after model selection. "
              "Use only the supplied fitted terms, coefficient estimates and attribute coding. Do not invent mechanisms or terms, "
              "do not make causal claims or claims of statistical significance, and do not refer to attributes that are not in "
              "the fitted terms. Return one valid JSON object only.")
    user = f'''Network: {case["network"]}
Description of the setting: {case["domain_description"]}
Directed: {"yes" if case["directed"] else "no"}
Model adequate under the goodness-of-fit check: {case["adequate"]}
Largest standardized goodness-of-fit residual: {case["gof_max_abs_z"]:.2f}

Fitted terms with their coefficient estimates (use the term strings before the colon exactly as written):
{term_lines}

Coding of the attributes used by these terms:
{attr_lines}

Mechanism labels and the term families that belong to each:
{labels}

{READING_TABLE}

What to return. There are two layers, for two kinds of reader.

Layer (a), for a researcher who will check the reading against the coefficients: "term_interpretations" has exactly one entry for every fitted term other than edges, with
- "term": the exact term string;
- "mechanism_labels": the one label of its family;
- "direction": the sign of its coefficient(s): increase = positive, decrease = negative, mixed = both signs. Direction is always the sign, not the direction of the substantive effect;
- "reading": the code of the matching row and sign in the table of standard readings;
- "interpretation": one or two sentences that apply that reading to this network. State the sign, say what is compared with what (name categories and the reference category where the term has them), and keep it conditional on the other terms. Term names may be used here.
An estimate with an absolute value above 1,000,000 stands for plus or minus infinity: the feature that the term counts does not occur in the observed network at all (negative) or occurs wherever it can (positive). Say this in the interpretation and read only the sign.
In both layers, do not rank the terms and do not call a tendency strong, weak, large or small from the size of its estimate: the estimates of different terms are on different scales. The one exception, in layer (a) only, is two terms of the same type measured in the same unit (for example two yes/no pair measures), whose estimates may be compared with each other.
In a directed network, keep in both layers to the direction of the tie as the description of the setting gives it (who names, asks or sends to whom); do not swap the actor who sends a tie and the actor who receives it.
"mechanisms" lists each label that has at least one fitted term, with the exact term strings and the direction (mixed when its terms differ in sign).

Layer (b), for a reader who knows the research setting but not this kind of model: "plain_summary" is one paragraph of at most 160 words that says, in the ordinary words of the setting, which actors or pairs are more or less likely to be tied. It covers every fitted term other than edges and follows the standard readings. One or two sentences per fitted term are enough; a model with few terms needs only a few sentences, and nothing is added to make it longer. It makes no statement about size: it says only what is more likely and what is less likely. It does not comment on the overall number of ties, and it does not mention how well the model fits unless the model is not adequate. It contains no term names, no numbers taken from the estimates, and none of these words: {BANNED_WORDS}. Write "more likely" or "tend to", never a causal wording. Where the meaning of a category code is not given, describe it as having the same or a different value of that attribute in ordinary words.

"fit_caution": if the model is not adequate, one plain sentence saying that this account does not reproduce some features of the observed network well and should be read with care, using none of the words listed above; the same sentence must be the last sentence of "plain_summary", word for word. If the model is adequate, "fit_caution" is "".

"limitations": specific limitations of this interpretation.

Return exactly:
{{"mechanisms":[{{"label":"{'|'.join(S.LABELS)}","terms":["exact fitted term"],"direction":"increase|decrease|mixed"}}],"term_interpretations":[{{"term":"exact fitted term","mechanism_labels":["label"],"direction":"increase|decrease|mixed","reading":"code from the table","interpretation":"one or two sentences"}}],"plain_summary":"one paragraph","fit_caution":"","limitations":["specific limitation"]}}'''
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


# ---------------------------------------------------------------------------------------------------------------
# Calls
# ---------------------------------------------------------------------------------------------------------------
def cell_dir(case: dict, alias: str, which: str) -> Path:
    method = alias if which != "val" else f"{alias}-{case['method']}"
    return RUNS / tag_of(which) / case["network"] / method / f"rep{case['rep']}"


def call_path(case: dict, alias: str, which: str) -> Path:
    return cell_dir(case, alias, which) / "llm_calls" / "0_stage4v3.json"


def run_cell(case: dict, alias: str, model: str, which: str) -> str:
    import llm
    d = cell_dir(case, alias, which)
    d.mkdir(parents=True, exist_ok=True)
    (d / "case.json").write_text(json.dumps(case, indent=1))
    try:
        rec = llm.chat_json(build_messages(case), call_path(case, alias, which),
                            seed=fe.CONFIG["seed_base"] + SEED_OFFSET + case["index"], model=model)
    except llm.TransportFailure as err:
        (d / "transport_failure.txt").write_text(str(err))
        return f"{alias:9s} {case['network']:22s} {case['method']:9s} rep{case['rep']}  TRANSPORT FAILURE"
    u = rec["usage"]
    return (f"{alias:9s} {case['network']:22s} {case['method']:9s} rep{case['rep']}  {'parsed' if rec['parsed'] is not None else 'UNPARSEABLE'}  "
            f"tokens {u['prompt_tokens']}+{u['completion_tokens']}  ${float(u['cost_usd'] or 0):.4f}  {rec['seconds']:.0f}s")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=["dev", "test", "val"], required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true"); g.add_argument("--trial", action="store_true"); g.add_argument("--all", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--show-prompt", type=int, default=None)
    a = ap.parse_args()
    cases = load_set(a.set)
    first = {}
    for c in cases:
        first.setdefault(c["network"], c)
    firsts = list(first.values())
    if a.dry_run:
        n_terms = sum(len(c["reference"]["terms"]) for c in cases)
        print(f"set {a.set} (tag {tag_of(a.set)}): {len(cases)} cases on {len(first)} networks; {n_terms} terms other than edges; "
              f"{sum(c['adequate'] for c in cases)} adequate")
        for c in cases[:400 if a.show_prompt is None else 0]:
            print(f"{c['index']:3d} {c['network']:22s} {c['method']:9s} rep{c['rep']} {'adequate' if c['adequate'] else 'usable  '} "
                  + " ".join(v["reading"] for v in c["reference"]["terms"].values()))
        if a.show_prompt is not None:
            for m in build_messages(cases[a.show_prompt]):
                print(f"\n[{m['role']}]\n{m['content']}")
            print("\n[expected readings]\n" + json.dumps({t: v["reading"] for t, v in cases[a.show_prompt]["reference"]["terms"].items()}, indent=1))
        return
    if a.set != "dev" and not FROZEN:
        raise SystemExit("the v3 prompt is not frozen yet: sets test and val cannot be run (PROTOCOL entry 'Stage IV v3', point 3)")
    os.environ.setdefault("FORGE_LLM_LEDGER", str(fe.EXP / "logs" / f"{tag_of(a.set)}_ledger.txt"))
    os.environ.setdefault("FORGE_LLM_BUDGET_USD", CAP_USD[a.set])
    if a.trial:
        todo = [(c, *S.MODELS[0], a.set) for c in firsts[:3]] + [(c, *S.MODELS[1], a.set) for c in firsts[:2]]
    else:
        todo = [(c, alias, model, a.set) for alias, model in S.MODELS for c in cases]
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        for line in pool.map(lambda t: run_cell(*t), todo):
            print(line, flush=True)
    spent = sum(float(x) for x in Path(os.environ["FORGE_LLM_LEDGER"]).read_text().split())
    print(f"ledger: {spent:.4f} USD over all calls of {tag_of(a.set)} so far (cap {os.environ['FORGE_LLM_BUDGET_USD']})")


if __name__ == "__main__":
    main()
