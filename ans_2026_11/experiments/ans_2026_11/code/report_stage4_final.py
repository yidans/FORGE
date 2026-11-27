#!/usr/bin/env python3
"""Stage IV, final report: prompt versions v1, v2 and v3 side by side.  PROTOCOL change log 2026-11-24, entries
"Stage IV v3" (21:55), point 5 of the author's instruction, and "Stage IV v3 冻结" (23:43).

  report_stage4_final.py [--partial]   ->  analysis/report_stage4_final.md
                                           analysis/stage4_sentences_v1_v2_v3.csv   (52 test models, every term, three versions)
                                           analysis/stage4_reading_tallies.csv

Nothing is called and nothing is scored anew here: the scores come from report_stage4.score (v1, v2, v3) and
report_stage4_v3.score_v3 (v3).  Section 4 adds keyword tallies of four kinds of reading error found when v1 and v2
were read.  They are counts of wording by fixed patterns (given below and in the report), written after v1 and v2 were
read and before v3 was scored; they are not judgements of correctness.
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import report_stage4 as P  # noqa: E402
import report_stage4_v3 as P3  # noqa: E402
import run_stage4 as S  # noqa: E402
import run_stage4_v3 as V  # noqa: E402

NAMES = P.NAMES
OUT = fe.EXP / "analysis"

# --- keyword patterns of section 4 (lower-cased text) ---------------------------------------------------------------
MUTUAL_CONDITIONAL = r"when|if |given that|where (the|a) |already|return|in the (opposite|reverse)"
MUTUAL_COUNT = (r"more (reciprocated|mutual)|reciprocated (ties|dyads|nominations|pairs) (are|is) more|tend to be reciprocated|"
                r"more likely to be (reciprocated|mutual)|tendency (for|toward).{0,30}reciproc")
# MATCH_BOTH and the first-occurrence rule for the degree terms were revised once, after the first tally (PROTOCOL 23:50).
MATCH_BOTH = (r"\bboth\b.{0,80}\b(and|or)\b.{0,60}\bboth\b|both kinds|both categories|both values|either (value|category)|"
              r"whatever (that|the|its) value|whichever (value|category)|count(s|ed)? (equally )?as (a )?match|"
              r"not (about )?(the )?(one |category |value |code )?\S{0,20} ?alone|\w+-\w+ pairs and \w+-\w+ pairs|"
              r"matching pairs (with|in|of) .{0,40}\band\b|or neither|\bneither\b")
EVEN = r"less concentrat|not concentrat|\beven(ly)?\b|spread|few(er)? (ties|nominations|partners|contacts|links|connections|co-?authors)|low(er)?[- ]degree"
CONCENTRATED = r"less even|not even|uneven|concentrat|centrali[sz]|hubs?\b|high(er)?[- ]degree|already have many|unequal|skew"


def degree_wording(text: str) -> str:
    """Which wording comes first in the sentence: 'even', 'concentrated' or 'none'."""
    a, b = re.search(EVEN, text.lower()), re.search(CONCENTRATED, text.lower())
    if not a and not b:
        return "none"
    if a and (not b or a.start() < b.start()):
        return "even"
    return "concentrated"


def has(pattern: str, text: str) -> bool:
    return bool(re.search(pattern, text.lower()))


def stored(case, alias, version):
    p = S.call_path(case, alias, version) if version in ("v1", "v2") else V.call_path(case, alias, "test")
    return json.loads(p.read_text())["parsed"] if p.exists() else None


def item_of(parsed, term: str, names: list[str]):
    """The entry for a term: under the term string, or else under one of its coefficient names (v1, v2)."""
    items = [it for it in ((parsed or {}).get("term_interpretations") or []) if isinstance(it, dict)]
    return next((it for it in items if it.get("term") == term), None) or next((it for it in items if it.get("term") in names), None)


def sentences(cases) -> list[dict]:
    rows = []
    for c in cases:
        coding = V.coding_of(c["network"])
        cmap = S.coefficient_map(c["terms"], list(c["coefficients"]))
        for alias, _ in S.MODELS:
            parsed = {v: stored(c, alias, v) for v in ("v1", "v2", "v3")}
            for t, ref in c["reference"]["terms"].items():
                attr = V.attr_of(t)
                row = {"network": c["network"], "rep": c["rep"], "language_model": NAMES[alias], "term": t, "family": S.family(t),
                       "variant": ref["variant"], "sign": ref["direction"],
                       "estimates": "; ".join(f"{n} = {c['coefficients'][n]:.4f}" for n in cmap[t]),
                       "attribute_coding": V.describe_attribute(attr, coding) if attr else "",
                       "standard_reading_code": ref["reading"]}
                for v in ("v1", "v2", "v3"):
                    it = item_of(parsed[v], t, cmap[t])
                    row[f"cited_exactly_{v}"] = int(bool(it) and it.get("term") == t)
                    row[f"direction_{v}"] = (it or {}).get("direction", "")
                    row[f"sentence_{v}"] = (it or {}).get("interpretation", "(term not returned)")
                row["reading_code_v3"] = (item_of(parsed["v3"], t, cmap[t]) or {}).get("reading", "")
                rows.append(row)
            rows.append({"network": c["network"], "rep": c["rep"], "language_model": NAMES[alias], "term": "(summary of the model)",
                         "family": "", "variant": "", "sign": "", "estimates": "", "attribute_coding": "", "standard_reading_code": "",
                         "sentence_v1": (parsed["v1"] or {}).get("summary", ""), "sentence_v2": (parsed["v2"] or {}).get("summary", ""),
                         "sentence_v3": (parsed["v3"] or {}).get("plain_summary", "")})
    return rows


def tallies(rows) -> list[dict]:
    out = []
    for lm in NAMES.values():
        sub = [r for r in rows if r["language_model"] == lm and r["family"]]
        for v in ("v1", "v2", "v3"):
            s = lambda r: r[f"sentence_{v}"]
            mut = [r for r in sub if r["family"] == "mutual"]
            nm2 = [r for r in sub if r["variant"] == "nodematch:binary"]
            gw = [r for r in sub if r["family"] in ("gwdegree", "gwidegree", "gwodegree")]
            ad = [r for r in sub if r["family"] == "absdiff" and r["sign"] == "decrease"]
            want = {"increase": "even", "decrease": "concentrated"}
            agree = sum(degree_wording(s(r)) == want[r["sign"]] for r in gw)
            oppose = sum(degree_wording(s(r)) not in (want[r["sign"]], "none") for r in gw)
            out.append({"language_model": lm, "version": v,
                        "mutual_n": len(mut), "mutual_conditional_wording": sum(has(MUTUAL_CONDITIONAL, s(r)) for r in mut),
                        "mutual_count_wording": sum(has(MUTUAL_COUNT, s(r)) for r in mut),
                        "nodematch2_n": len(nm2), "nodematch2_names_both_kinds_of_match": sum(has(MATCH_BOTH, s(r)) for r in nm2),
                        "gwdegree_n": len(gw), "gwdegree_wording_of_fixed_reading": agree, "gwdegree_opposite_wording": oppose,
                        "gwdegree_neither": len(gw) - agree - oppose,
                        "absdiff_negative_n": len(ad), "absdiff_direction_field_is_sign": sum(r[f"direction_{v}"] == "decrease" for r in ad),
                        "terms_n": len(sub), "terms_cited_by_coefficient_name": sum(r[f"sentence_{v}"] != "(term not returned)" and not r[f"cited_exactly_{v}"] for r in sub),
                        "terms_not_returned": sum(r[f"sentence_{v}"] == "(term not returned)" for r in sub)})
    return out


def pct(a, b):
    return "—" if not b else f"{a}/{b} ({100 * a / b:.1f}%)"


def original_table(rows_by_version) -> list[str]:
    out = ["| prompt | language model | models | label F1 | terms cited exactly | direction per term | direction per mechanism | term label |",
           "|" + "---|" * 8]
    for v, rows in rows_by_version.items():
        for alias, _ in S.MODELS:
            sub = [r for r in rows if r["model"] == alias]
            n = len(sub); sm = lambda k: sum(r[k] for r in sub)
            out.append(f"| {v} | {NAMES[alias]} | {n} | {sm('f1') / n:.3f} | {pct(sm('citations_exact'), sm('citations'))} | "
                       f"{pct(sm('term_dir_ok'), sm('terms_n'))} | {pct(sm('mech_dir_ok'), sm('mech_dir_n'))} | {pct(sm('term_label_ok'), sm('terms_n'))} |")
    return out


def new_table(sets: dict) -> list[str]:
    out = ["| set | language model | models | answered | reading code per term | no causal wording | no significance claim | "
           "no attribute outside the model | fit note right, inadequate | fit note right, adequate | plain summary free of listed words | "
           "at most 160 words | median words |", "|" + "---|" * 13]
    for name, rows in sets.items():
        for alias, _ in S.MODELS:
            sub = [r for r in rows if r["model"] == alias]
            if not sub:
                continue
            n = len(sub); sm = lambda k, rs=sub: sum(r[k] for r in rs)
            free = lambda k: sum(r["status"] == "ok" and not r[k] for r in sub)
            bad, good = [r for r in sub if not r["adequate"]], [r for r in sub if r["adequate"]]
            words = sorted(r["plain_words"] for r in sub)
            out.append(f"| {name} | {NAMES[alias]} | {n} | {sum(r['status'] == 'ok' for r in sub)} | {pct(sm('reading_ok'), sm('reading_n'))} | "
                       f"{pct(free('flag_causal'), n)} | {pct(free('flag_significance'), n)} | {pct(free('flag_outside_attribute'), n)} | "
                       f"{pct(sm('fit_note_ok', bad), len(bad))} | {pct(sm('fit_note_ok', good), len(good))} | {pct(sm('plain_clean'), n)} | "
                       f"{pct(sm('plain_max160'), n)} | {words[len(words) // 2]} |")
    return out


def by_variant(which: str) -> list[str]:
    """Reading code right, by type of term (validation set), from the stored replies."""
    cases = V.load_set(which)
    tally = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    for alias, _ in S.MODELS:
        for c in cases:
            p = V.call_path(c, alias, which)
            parsed = json.loads(p.read_text())["parsed"] if p.exists() else None
            items = {it.get("term"): it for it in ((parsed or {}).get("term_interpretations") or []) if isinstance(it, dict)}
            for t, ref in c["reference"]["terms"].items():
                cell = tally[ref["variant"]][alias]
                cell[1] += 1
                cell[0] += int(t in items and str(items[t].get("reading", "")).strip().strip("[]") == ref["reading"])
    out = ["| type of term | " + " | ".join(NAMES[a] for a, _ in S.MODELS) + " |", "|---|" + "---|" * len(S.MODELS)]
    for var in sorted(tally, key=lambda k: -tally[k][S.MODELS[0][0]][1]):
        out.append(f"| `{var}` | " + " | ".join(pct(*tally[var][a]) for a, _ in S.MODELS) + " |")
    return out


def misses(which: str) -> list[str]:
    """Where the term-level errors of a set come from: by language model, kind of error and type of term."""
    cases = V.load_set(which)
    tally, notes = collections.Counter(), []
    for alias, _ in S.MODELS:
        for c in cases:
            parsed = json.loads(V.call_path(c, alias, which).read_text())["parsed"]
            items = {it.get("term"): it for it in ((parsed or {}).get("term_interpretations") or []) if isinstance(it, dict)}
            for t, ref in c["reference"]["terms"].items():
                it = items.get(t)
                coefs = [c["coefficients"][n] for n in ref["coefficients"]]
                boundary = any(abs(x) > 1e6 for x in coefs)
                if it is None:
                    tally[(alias, "term not returned under its exact string", ref["variant"], boundary)] += 1
                    continue
                if it.get("direction") != ref["direction"]:
                    tally[(alias, f"direction: answered {it.get('direction')}, signs are {ref['direction']}", ref["variant"], boundary)] += 1
                if str(it.get("reading", "")).strip().strip("[]") != ref["reading"]:
                    tally[(alias, f"reading code: answered {it.get('reading')}, table gives {ref['reading']}", ref["variant"], boundary)] += 1
    out = ["| language model | error | type of term | term has an infinite estimate | count |", "|---|---|---|---|---|"]
    for (alias, kind, var, b), n in sorted(tally.items(), key=lambda kv: (kv[0][0], kv[0][2], kv[0][1])):
        out.append(f"| {NAMES[alias]} | {kind} | `{var}` | {'yes' if b else 'no'} | {n} |")
    return out


def example(rows, network, rep_k, term, lm) -> list[str]:
    r = next(x for x in rows if x["network"] == network and x["rep"] == rep_k and x["term"] == term and x["language_model"] == lm)
    out = [f"`{network}` (model first reported by run {rep_k}), `{term}`, {lm}; {r['estimates']}" + (f"; coding: {r['attribute_coding']}" if r["attribute_coding"] else ""), ""]
    for v in ("v1", "v2", "v3"):
        out.append(f"- {v}: {r[f'sentence_{v}']}")
    return out + [""]


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument("--partial", action="store_true"); a = ap.parse_args()
    test = V.load_set("test")
    rows = sentences(test)
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(OUT / "stage4_sentences_v1_v2_v3.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, restval=""); w.writeheader(); w.writerows(rows)
    tl = tallies(rows)
    with open(OUT / "stage4_reading_tallies.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(tl[0])); w.writeheader(); w.writerows(tl)

    base = S.load_cases()
    v1, v2 = P.collect(base, "v1", True), P.collect(base, "v2", True)
    sets = {}
    for which, label in (("dev", "development (10 Forge models, prompt written here)"),
                         ("test", "test (52 Forge models; evaluation after iteration)"),
                         ("val", "independent validation (311 models of the comparison methods)")):
        sets[label] = P3.collect(which, a.partial)[1]
    labels = list(sets)
    cost = {k: sum(r["cost_usd"] for r in rs) for k, rs in sets.items()}
    val_rows = sets[labels[2]]
    T = {(t["language_model"], t["version"]): t for t in tl}

    md = ["# Stage IV: interpretation of fitted models, prompt versions v1, v2 and v3 side by side", "",
          "Protocol: `PROTOCOL.md`, change log of 2026-11-24 (entries 19:45, 20:00, 21:55, 23:39, 23:41, 23:43). All three versions are post hoc "
          "additions to the ANS experiments. Stages I–III were not rerun; no selected model, coefficient or goodness-of-fit result changed.", "",
          "- **v1**: terms and estimates in, labels, direction and one sentence per term out. Run first.",
          "- **v2**: v1 plus a fixed reading of the geometrically weighted degree terms and a definition of direction as the sign of the coefficient. Written after the v1 sentences on the 52 test models had been read.",
          "- **v3**: coding of every attribute in the input, a table of standard readings by type of term, and two layers of output "
          "(a technical reading per term with a reading code; a plain summary without term names or statistical vocabulary). The reading table and the scoring were written before any v3 call; "
          "the prompt was adjusted in three rounds on the 10 Forge models of the development networks and then frozen.", "",
          "## 1. The three original scores on the 52 test models", "",
          "Same models, same two language models, same scoring function (`report_stage4.score`, unchanged since v1).", ""]
    md += original_table({"v1": v1, "v2": v2, "v3": sets[labels[1]]})
    md += ["", "For v3 this is an **evaluation after iteration**: the rules of v2 and the reading table of v3 were written after replies on these 52 models had been read. "
           "The v3 input also lists each term next to its coefficients, which is why Claude Sonnet 5.5 no longer cites coefficient names in place of terms.", "",
           "## 2. v3: scores on the three sets", "",
           "`reading code per term` checks only that the reply chose the row and sign of the reading table that the term type, the number of categories and the sign of the coefficient determine. "
           "Whether the sentence itself is right is left to the two human judges (section 6). The three screens are fixed keyword lists; every hit is listed in `stage4v3_<set>_flagged.csv` and a hit is counted whether or not it is a false alarm.", ""]
    md += new_table(sets)
    md += ["", "The plain summary had a rule of 80–160 words in the first development round. It was changed to “at most 160 words” in the second round, because the lower bound made the "
           "language models pad the summaries of two-term models (PROTOCOL 23:39). The original 80–160 count is still in the score files.", "",
           "The validation models were reported by stepwise, hill-climb from null, random local search, random search and TPE on the 17 test networks, exclude every model that Forge also reported, "
           "and had never been interpreted by any version of Stage IV. No v3 reply on the test or validation set was seen before the prompt was frozen.", "",
           "### Validation set: reading code right, by type of term", ""]
    md += by_variant("val")
    md += ["", "### Validation set: by method that reported the model", "",
           "| method | models | " + " | ".join(f"reading code, {NAMES[a]}" for a, _ in S.MODELS) + " |", "|---|---|" + "---|" * len(S.MODELS)]
    for m in sorted({r["method"] for r in val_rows}):
        cells = []
        for alias, _ in S.MODELS:
            sub = [r for r in val_rows if r["method"] == m and r["model"] == alias]
            cells.append(pct(sum(r["reading_ok"] for r in sub), sum(r["reading_n"] for r in sub)))
        md.append(f"| {m} | {len({(r['network'], r['spec_hash']) for r in val_rows if r['method'] == m})} | " + " | ".join(cells) + " |")

    md += ["", "### Validation set: every term-level error", "",
           "All of them are on terms with several coefficients (`nodemix`, `nodematch(diff=TRUE)`, `nodeifactor`, `nodeofactor`) or a term returned under a coefficient name. "
           "None of these term types occurred in the development set.", ""]
    md += misses("val")
    md += ["", "## 3. Flagged passages in v3", ""]
    for which, label in zip(("dev", "test", "val"), labels):
        f = OUT / (f"stage4v3_{which}_flagged.csv" if which != "dev" else f"stage4v3_dev_{V.ITERATION}_flagged.csv")
        hits = list(csv.DictReader(open(f))) if f.exists() else []
        kinds = collections.Counter((h["kind"], h["match"].lower()) for h in hits)
        md.append(f"- **{label}**: {len(hits)} hits in {len({(h['model'], h['network'], h['rep'], h['method']) for h in hits})} replies"
                  + (": " + "; ".join(f"{k} “{w}” × {n}" for (k, w), n in kinds.most_common(12)) if hits else "") + ".")
    md += ["", "What the hits are (read by the assistant; every hit stays counted in section 2, and the lists are there for the author to check):", "",
           "- **Attributes outside the model, validation set, Claude Sonnet 5.5 (21 of 311 replies).** In nearly all of them the plain summary ends with a sentence of the kind "
           "“The model uses no information about grade, race or sex, so it says nothing about …”. The sentence makes no claim about these attributes, but it does name attributes that are not in the fitted terms, "
           "which the prompt forbids. This did not occur in the development replies and so was not addressed before the freeze. A few hits are ordinary words that are also attribute names (“group”, “type”).",
           "- **Causal wording, `chemnet` (test: 3 replies of GPT-5.4; validation: 2 of each language model).** Every hit is the word “influence” in the name of the covariate `infrep` (influence reputation).",
           "- **Vocabulary in the plain summary (validation: 1 reply of each language model).** “in terms of” and “attribute terms”.",
           "- **Development and test set.** “pair-level” (attribute `level`) and “contacts in common” (attribute `contact`).", "",
           "## 4. Reading errors found in v1 and v2, and the same counts for v3", "",
           "These are the errors found by reading the v1 and v2 sentences on the 52 test models (`report_stage4_reading.md` for v1; PROTOCOL 21:55, point 1). "
           "The columns for the degree terms, `mutual` and two-category `nodematch` are **keyword tallies** by the fixed patterns in `code/report_stage4_final.py`: "
           "they count wording, not correctness, and v3 was written to produce this wording. The columns for `absdiff` and for citations are exact counts from the reply fields.", "",
           "| error found | counted how | " + " | ".join(f"{lm}, {v}" for lm in NAMES.values() for v in ("v1", "v2", "v3")) + " |", "|---|---|" + "---|" * 6]
    line = lambda name, how, num, den: md.append(f"| {name} | {how} | " + " | ".join(pct(T[(lm, v)][num], T[(lm, v)][den]) for lm in NAMES.values() for v in ("v1", "v2", "v3")) + " |")
    line("Degree terms (`gwdegree`, `gwidegree`, `gwodegree`): positive read as concentration, negative as evenness, or no reading given", "sentence uses the wording of the fixed reading for its sign (keyword)", "gwdegree_wording_of_fixed_reading", "gwdegree_n")
    line("", "sentence uses the opposite wording (keyword)", "gwdegree_opposite_wording", "gwdegree_n")
    line("`mutual` read as the number of reciprocated pairs, not as the chance of a tie given the opposite tie", "sentence has conditional wording (keyword)", "mutual_conditional_wording", "mutual_n")
    line("", "sentence has count or tendency wording (keyword)", "mutual_count_wording", "mutual_n")
    line("`nodematch` on an attribute with two categories read as “both in category 1” only", "sentence names both kinds of match (keyword)", "nodematch2_names_both_kinds_of_match", "nodematch2_n")
    line("Negative `absdiff`: `direction` gives the direction of the similarity effect, not the sign", "`direction` field is `decrease` (exact)", "absdiff_direction_field_is_sign", "absdiff_negative_n")
    line("Term returned under the name of a coefficient", "terms cited by coefficient name (exact)", "terms_cited_by_coefficient_name", "terms_n")
    md += ["", "Other points from the reading of v1 and v2 that have no count: closure and two-path sentences were phrased in the vocabulary of the statistic; the v1 and v2 summaries used term names and words such as “homophily” and “GOF”; "
           "no version before v3 was told how the attributes are coded, so the sentences on categorical terms could not name a reference category.", "",
           "### The Swiss example (two-category `nodematch`)", ""]
    sw = next((r for r in rows if r["network"] == "swiss_coauthor" and r["variant"] == "nodematch:binary"), None)
    if sw:
        for lm in NAMES.values():
            md += example(rows, "swiss_coauthor", sw["rep"], sw["term"], lm)
    mu = next((r for r in rows if r["family"] == "mutual" and has(MUTUAL_COUNT, r["sentence_v2"]) and r["language_model"] == NAMES["sonnet55"]), None)
    if mu:
        md += ["### A `mutual` example", ""] + example(rows, mu["network"], mu["rep"], "mutual", NAMES["sonnet55"]) + example(rows, mu["network"], mu["rep"], "mutual", NAMES["gpt54"])
    gw = next((r for r in rows if r["family"] in ("gwdegree", "gwidegree", "gwodegree") and r["sign"] == "increase"
               and degree_wording(r["sentence_v1"]) == "concentrated"), None)
    if gw:
        md += ["### A degree-term example", ""] + example(rows, gw["network"], gw["rep"], gw["term"], gw["language_model"])
    if sw:
        md += ["### Summary of the same Swiss model in the three versions (GPT-5.4)", ""]
        s = next(r for r in rows if r["network"] == "swiss_coauthor" and r["rep"] == sw["rep"] and r["term"] == "(summary of the model)" and r["language_model"] == NAMES["gpt54"])
        md += [f"- {v}: {s[f'sentence_{v}']}" for v in ("v1", "v2", "v3")] + [""]

    md += ["## 5. Cost", "",
           "| run | calls | cost (USD) |", "|---|---|---|",
           f"| v1, 52 test models | {len(v1)} | {sum(r['cost_usd'] for r in v1):.3f} |",
           f"| v2, 52 test models | {len(v2)} | {sum(r['cost_usd'] for r in v2):.3f} |",
           "| v3, development rounds i1–i3 (incl. the 5 trial calls) | 60 | 1.055 |",
           f"| v3, 52 test models | {len(sets[labels[1]])} | {cost[labels[1]]:.3f} |",
           f"| v3, validation models | {len(val_rows)} | {cost[labels[2]]:.3f} |", "",
           "## 6. What these numbers do and do not show", "",
           "- The scores of sections 1 and 2 are mechanical. They show that the replies keep the fitted terms, the mechanism labels and the signs, choose the row of the reading table that matches the term, "
           "and follow the rules on vocabulary and on the note for inadequate models. On the validation set this holds for models the prompt was not written on.",
           "- They do not show that a sentence is a correct reading, or that the plain summary is understood by its intended readers. The reading codes come from a table that the prompt itself contains.",
           "- Reading correctness is to be judged by two people independently: `stage4v3_test_sentences_for_judges.csv` and `stage4v3_val_sentences_for_judges.csv` contain every layer (a) sentence and every plain summary, "
           "with the estimates, the attribute coding and the standard reading code, and two empty columns (`reading_correct_author`, `reading_correct_colleague`). Nothing has been filled in.",
           "- The development set had no `nodematch`, `nodefactor`, `nodemix`, `gwdegree` or `gwidegree` term. The reading-table rows for these terms were written from the ergm documentation and were first applied on the test and validation sets. "
           "The term-level errors on the validation set are all on such terms, mostly where one of several coefficients is infinite or the coefficients differ in sign.",
           "- The validation run was interrupted once by the provider (in-flight credit limit) after 531 of 622 calls and resumed; no call failed and none was repeated (PROTOCOL 2026-11-24 23:58).",
           "- No user study has been done.", ""]
    (OUT / "report_stage4_final.md").write_text("\n".join(md))
    print("\n".join(md[:12])); print(f"... wrote analysis/report_stage4_final.md ({len(md)} lines), stage4_sentences_v1_v2_v3.csv ({len(rows)} rows), stage4_reading_tallies.csv")


if __name__ == "__main__":
    main()
