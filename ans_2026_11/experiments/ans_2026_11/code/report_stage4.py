#!/usr/bin/env python3
"""Scores of the Stage IV (post-fit interpretation) evaluation.  PROTOCOL change log 2026-11-24 19:45, point 4.
Since 2026-11-24 20:00 the report shows prompt versions v1 and v2 side by side; the scoring (`score`) is unchanged.

  report_stage4.py --trial     score whatever calls exist, print to the screen, write nothing
  report_stage4.py             all cases must have a call for both language models and both versions;
                               writes analysis/report_stage4.md, analysis/stage4_scores.csv and
                               analysis/stage4v2_gwdegree_sentences.csv (v2 sentences for the author to judge)

The answer key comes mechanically from the terms and estimates given to the language model (run_stage4.reference).
The scores check that an interpretation is faithful to the fitted model (terms, labels, signs).  They do not check
whether it is useful to an analyst.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import run_stage4 as S  # noqa: E402

NAMES = {"gpt54": "GPT-5.4", "sonnet55": "Claude Sonnet 5.5"}


def norm_label(value) -> str | None:
    s = re.sub(r"[^a-z]+", "_", str(value).lower()).strip("_")
    return s if s in S.LABELS else None


def norm_direction(value) -> str:
    text = str(value or "unclear").lower()
    if "increas" in text or "positive" in text:
        return "increase"
    if "decreas" in text or "negative" in text:
        return "decrease"
    if "mixed" in text or "both" in text:
        return "mixed"
    return "unclear"


def score(parsed, case: dict) -> dict:
    ref, supplied = case["reference"], case["terms"]
    fitted = [t for t in supplied if t != "edges"]
    mechanisms = parsed.get("mechanisms") if isinstance(parsed, dict) else None
    mechanisms = [m for m in mechanisms if isinstance(m, dict)] if isinstance(mechanisms, list) else []
    predicted, cited, unknown = {}, [], 0
    for m in mechanisms:
        label = norm_label(m.get("label"))
        if label:
            predicted[label] = norm_direction(m.get("direction"))
        else:
            unknown += 1
        cited += [t for t in (m.get("terms") or []) if isinstance(t, str)]
    expected, found = set(ref["mechanisms"]), set(predicted)
    tp, fp, fn = len(expected & found), len(found - expected), len(expected - found)
    precision = tp / len(found) if found else 0.0
    recall = tp / len(expected)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    mech_dir_ok = sum(predicted[l] == ref["directions"][l] for l in expected & found)
    items = parsed.get("term_interpretations") if isinstance(parsed, dict) else None
    by_term = {}
    for it in (items if isinstance(items, list) else []):
        if isinstance(it, dict) and isinstance(it.get("term"), str):
            by_term.setdefault(it["term"], it)
    covered = [t for t in fitted if t in by_term]

    def labels_of(it):
        raw = it.get("mechanism_labels")
        return {norm_label(x) for x in (raw if isinstance(raw, list) else [raw])} - {None}

    exact = sum(t in supplied for t in cited)
    return {
        "labels_expected": len(expected), "labels_found": len(found), "tp": tp, "fp": fp, "fn": fn,
        "precision": precision, "recall": recall, "f1": f1, "unknown_labels": unknown,
        "mech_dir_n": len(expected), "mech_dir_ok": mech_dir_ok,
        "terms_n": len(fitted), "terms_covered": len(covered),
        "term_dir_ok": sum(norm_direction(by_term[t].get("direction")) == ref["terms"][t]["direction"] for t in covered),
        "term_label_ok": sum(labels_of(by_term[t]) == {ref["terms"][t]["label"]} for t in covered),
        "terms_with_sentence": sum(isinstance(by_term[t].get("interpretation"), str) and bool(by_term[t]["interpretation"].strip()) for t in covered),
        "terms_not_supplied": sum(t not in supplied for t in by_term),
        "citations": len(cited), "citations_exact": exact, "strict_cell": int(bool(cited) and exact == len(cited)),
    }


def collect(cases, version: str, require_all: bool):
    rows, missing = [], []
    for alias, model in S.MODELS:
        for c in cases:
            d = S.cell_dir(c, alias, version)
            p = S.call_path(c, alias, version)
            base = {"version": version, "model": alias, "network": c["network"], "batch": c["batch"], "rep": c["rep"],
                    "spec_hash": c["spec_hash"], "adequate": int(c["adequate"])}
            if not p.exists():
                if (d / "transport_failure.txt").exists():
                    rows.append({**base, "status": "no_completion", "cost_usd": 0.0, "prompt_tokens": "", "completion_tokens": "",
                                 "seconds": "", **score(None, c)})
                else:
                    missing.append((version, alias, c["network"], c["rep"]))
                continue
            rec = json.loads(p.read_text())
            if rec["messages"] != S.build_messages(c, version):
                raise RuntimeError(f"stored call does not match the current prompt: {p}")
            if rec.get("model_returned") and not str(rec["model_returned"]).startswith(model):
                raise RuntimeError(f"answered by {rec['model_returned']}, asked {model}: {p}")
            u = rec["usage"]
            rows.append({**base, "status": "ok" if rec["parsed"] is not None else "unparseable",
                         "cost_usd": float(u["cost_usd"] or 0), "prompt_tokens": u["prompt_tokens"],
                         "completion_tokens": u["completion_tokens"], "seconds": round(rec["seconds"], 1), **score(rec["parsed"], c)})
    if missing and require_all:
        raise SystemExit(f"{len(missing)} cells have no call yet, e.g. {missing[:5]}; run run_stage4.py --all --version {version} first")
    return rows


def pct(a, b):
    return "—" if not b else f"{a}/{b} ({100 * a / b:.1f}%)"


def table(rows, subsets):
    out = ["| language model, prompt | models | answered | label precision | label recall | label F1 | direction, per term | direction, per mechanism | "
           "terms covered | term label correct | exact citations | all citations exact | terms not supplied |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for title, keep in subsets:
        for alias, _ in S.MODELS:
            for version in S.VERSIONS:
                sub = [r for r in rows if r["model"] == alias and r["version"] == version and keep(r)]
                if not sub:
                    continue
                n = len(sub)
                ok = [r for r in sub if r["status"] == "ok"]
                sm = lambda k: sum(r[k] for r in sub)          # failures count in every denominator
                mean = lambda k: sum(r[k] for r in sub) / n
                out.append(f"| {NAMES[alias]}, {version}{title} | {n} | {len(ok)} | {mean('precision'):.3f} | {mean('recall'):.3f} | {mean('f1'):.3f} | "
                           f"{pct(sm('term_dir_ok'), sm('terms_n'))} | {pct(sm('mech_dir_ok'), sm('mech_dir_n'))} | "
                           f"{pct(sm('terms_covered'), sm('terms_n'))} | {pct(sm('term_label_ok'), sm('terms_n'))} | "
                           f"{pct(sm('citations_exact'), sm('citations'))} | {sm('strict_cell')}/{n} | {sm('terms_not_supplied')} |")
    return out


def degree_sentences(cases, version: str):
    """Every sentence on a geometrically weighted degree term, for the author to judge (PROTOCOL 2026-11-24 20:00, point 3)."""
    rows = []
    for c in cases:
        ref = c["reference"]["terms"]
        for alias, _ in S.MODELS:
            p = S.call_path(c, alias, version)
            parsed = json.loads(p.read_text())["parsed"] if p.exists() else None
            items = (parsed or {}).get("term_interpretations") or []
            for term, v in ref.items():
                if S.family(term) not in ("gwdegree", "gwidegree", "gwodegree"):
                    continue
                # a term returned under its coefficient name is still listed, so that no sentence is left out
                hit = next((it for it in items if isinstance(it, dict) and it.get("term") in [term] + v["coefficients"]), None)
                rows.append({"network": c["network"], "term": term, "estimate": round(c["coefficients"][v["coefficients"][0]], 4),
                             "sentence": (hit or {}).get("interpretation", "") if hit else "(term not returned)",
                             "language_model": NAMES[alias], "model_index": c["index"], "rep": c["rep"],
                             "direction_field": (hit or {}).get("direction", ""), "reading_correct_(author)": ""})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(); ap.add_argument("--trial", action="store_true"); a = ap.parse_args()
    cases = S.load_cases()
    rows = [r for version in S.VERSIONS for r in collect(cases, version, require_all=not a.trial)]
    everything = [("", lambda r: True)]
    if a.trial:
        print("\n".join(table(rows, everything)))
        for version in S.VERSIONS:
            sub = [r for r in rows if r["version"] == version]
            print(f"{version}: calls {len(sub)}, cost {sum(r['cost_usd'] for r in sub):.4f} USD")
        return
    n_terms = sum(len(c["reference"]["terms"]) for c in cases)
    nets = sorted({c["network"] for c in cases})
    flips = sum(len(c["sign_differs_in_s2"]) for c in cases)
    mixed = sum(v["direction"] == "mixed" for c in cases for v in c["reference"]["terms"].values())
    cost = {(v, alias): sum(r["cost_usd"] for r in rows if r["model"] == alias and r["version"] == v) for v in S.VERSIONS for alias, _ in S.MODELS}
    deg = degree_sentences(cases, "v2")
    md = ["# Stage IV: interpretation of the fitted models by two language models (prompt versions v1 and v2)", "",
          "Generated by `code/report_stage4.py`; calls made by `code/run_stage4.py`. Rules: PROTOCOL change log 2026-11-24, entries 19:45 (v1) "
          "and 20:00 (v2). **Post hoc addition**: this evaluation was added on 2026-11-24, after all other results were known. It changes no "
          "selected model, coefficient or goodness-of-fit result. The v1 report as first written is kept in `analysis/report_stage4_v1.md`.", "",
          f"**What was interpreted.** The models Forge reports after {S.B_MAIN} fits on the test networks (both batches), usable under "
          f"S_eval-L, once per distinct model per network, with at least one term other than `edges`: {len(cases)} models on {len(nets)} "
          f"networks, {n_terms} terms other than `edges`. Each language model received the terms, the coefficient estimates (seed block s1), "
          "the domain description, and whether the model is adequate; it returned mechanism labels with the terms that support them, "
          "and for every term a label, the direction of its coefficient and one sentence. Both versions use the same models, language "
          "models, settings and seeds.", "",
          "**The two prompt versions.** v1 is the prompt fixed before any call. v2 is v1 plus two definitions, written by the author after "
          "reading the v1 replies (`analysis/report_stage4_reading.md`): (i) direction means the sign of the coefficient; (ii) a fixed "
          "reading of `gwdegree`, `gwidegree` and `gwodegree`: a positive coefficient means a more even degree distribution, a negative "
          "one a more concentrated distribution (Hunter 2007; Levy 2016). v2 was written after seeing v1 on these same models and is "
          "evaluated on the same models, so the difference between the rows shows whether the replies follow the two added definitions; "
          "it is not a validation on new models. In v2 the direction score measures whether the stated sign is reproduced.", "",
          "**What the scores mean.** The answer key follows mechanically from the terms and estimates, and the scoring is the same for "
          "both versions. Label precision / recall / F1: the set of mechanism labels in the answer against the set implied by the terms, "
          "mean over models. Direction: the sign of the coefficient(s) of a term (per term: among all terms other than `edges`, counted "
          "correct only when the term is returned with its exact string and the right direction; per mechanism: as in the earlier "
          "version of this evaluation). Exact citations: term strings cited under a mechanism that equal a supplied term. An answer that "
          "could not be parsed counts as wrong everywhere.", "",
          "**What they do not mean.** The scores show whether an interpretation stays faithful to the fitted model. They do not show "
          "whether it is useful or understandable to an analyst; no expert or user evaluation was done. Whether the sentence on a "
          "geometrically weighted degree term gives the right reading is not scored here: all v2 sentences on these terms "
          f"({len(deg)} sentences) are in `analysis/stage4v2_gwdegree_sentences.csv` for the author to judge one by one.", "",
          "## All models", ""]
    md += table(rows, everything)
    md += ["", "## By batch of test networks and by adequacy", ""]
    md += table(rows, [(", first batch", lambda r: r["batch"] == 1), (", second batch", lambda r: r["batch"] == 2),
                       (", adequate models", lambda r: r["adequate"] == 1), (", usable but not adequate", lambda r: r["adequate"] == 0)])
    cols = [(alias, v) for alias, _ in S.MODELS for v in S.VERSIONS]
    md += ["", "## By network", "", "Cells: direction per term; exact citations.", "",
           "| network | models | terms | " + " | ".join(f"{NAMES[a]}, {v}" for a, v in cols) + " |", "|---|---|---|" + "---|" * len(cols)]
    for net in dict.fromkeys(c["network"] for c in cases):
        cells = []
        for alias, v in cols:
            sub = [r for r in rows if r["model"] == alias and r["version"] == v and r["network"] == net]
            cells.append(f"{sum(r['term_dir_ok'] for r in sub)}/{sum(r['terms_n'] for r in sub)}; "
                         f"{sum(r['citations_exact'] for r in sub)}/{sum(r['citations'] for r in sub)}")
        sub = [c for c in cases if c["network"] == net]
        md.append(f"| {net} | {len(sub)} | {sum(len(c['reference']['terms']) for c in sub)} | " + " | ".join(cells) + " |")
    md += ["", "## Notes", ""]
    for v in S.VERSIONS:
        sub = [r for r in rows if r["version"] == v]
        bad = [r for r in sub if r["status"] != "ok"]
        md.append(f"- {v}: calls {len(sub)}; without a usable answer: {len(bad)}"
                  + (" (" + ", ".join(f"{NAMES[r['model']]} {r['network']} rep{r['rep']}: {r['status']}" for r in bad) + ")" if bad else "") + ". "
                  + "Cost: " + ", ".join(f"{NAMES[a]} {cost[(v, a)]:.3f} USD" for a, _ in S.MODELS)
                  + f"; total {sum(cost[(v, a)] for a, _ in S.MODELS):.3f} USD.")
    md += [f"- Terms whose coefficients have both signs (reference direction `mixed`): {mixed} of {n_terms}. "
           f"Coefficients whose sign differs between the two seed blocks of S_eval-L: {flips} (the answer key uses block s1, the one shown to the language model).",
           "- Networks without a case: `faux_magnolia` (no usable reported model after 12 fits). Models with `edges` only are not cases.",
           "- Per-model scores for both versions: `analysis/stage4_scores.csv`. Every call with its full prompt and reply: "
           "`runs/ans-p5/stage4/` (v1) and `runs/ans-p5/stage4v2/` (v2).", ""]
    (fe.EXP / "analysis" / "report_stage4.md").write_text("\n".join(md))
    with open(fe.EXP / "analysis" / "stage4_scores.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(fe.EXP / "analysis" / "stage4v2_gwdegree_sentences.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(deg[0].keys())); w.writeheader()
        w.writerows(sorted(deg, key=lambda r: (r["model_index"], r["term"], r["language_model"])))
    print("\n".join(md[md.index("## All models"):md.index("## By batch of test networks and by adequacy")]))
    print(f"wrote analysis/report_stage4.md, analysis/stage4_scores.csv ({len(rows)} calls) and "
          f"analysis/stage4v2_gwdegree_sentences.csv ({len(deg)} sentences)")


if __name__ == "__main__":
    main()
