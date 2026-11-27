#!/usr/bin/env python3
"""Scoring of Stage IV v3.  PROTOCOL change log 2026-11-24, entry "Stage IV v3", point 7 (fixed before any v3 call).

  report_stage4_v3.py --set dev [--partial]     scores of one set, printed; --partial scores the calls that exist
  report_stage4_v3.py --set test --export       also writes the per-reply scores, the list of flagged passages and
                                                the sheet for the two human judges under analysis/

(a)-(c) are the three original scores, computed by the unchanged report_stage4.score.
(d) reading code per term against the table of standard readings; (e) keyword screen for causal wording, claims of
significance and attributes outside the model; (f) note on an inadequate model; (g) statistical vocabulary in the
plain summary; (h) export of every sentence for two independent human judges (their columns are left empty here).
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
import report_stage4 as P  # noqa: E402
import run_stage4 as S  # noqa: E402
import run_stage4_v3 as V  # noqa: E402

NAMES = P.NAMES
NEGATION = re.compile(r"\b(not|no|never|without|cannot|can't|rather than|nor)\b", re.I)
CAUSAL = [r"\bcaus\w*", r"\bleads? to\b", r"\bled to\b", r"\bdrives?\b", r"\bdriven by\b", r"\bresults? in\b", r"\binfluenc\w*",
          r"\bimpact\w*", r"\beffect of\b", r"\bexplains? why\b"]
SIGNIFICANCE = [r"\bsignifican\w*", r"\bp-?values?\b", r"\bp\s*[<=]"]
FAMILIES = sorted({f for fams in S.LABELS.values() for f in fams} | {"edges", "dgwdsp"}, key=len, reverse=True)
JARGON = [r"\bergms?\b", r"exponential random graph", r"\bgof\b", r"goodness[- ]of[- ]fit", r"\bclosure\b", r"homophil\w*",
          r"\bcoefficients?\b", r"\bestimates?\b", r"\bestimated\b", r"\bparameters?\b", r"\bstatistics?\b", r"\bstatistical\w*",
          r"\bsignifican\w*", r"\blog[- ]odds\b", r"\bodds\b", r"\bconditional\w*", r"\bdyad(s|ic)?\b", r"\btriad(s|ic)?\b",
          r"\btransitiv\w*", r"\bdegrees?\b", r"\bgeometrically\b", r"\btwo[- ]paths?\b", r"\bisolates\b", r"\bdecay\b",
          r"\bcovariates?\b", r"\bterms?\b", r"\bnodes?\b", r"\bedges?\b", r"\bvert(ex|ices)\b",
          r"\b(" + "|".join(f for f in FAMILIES if f not in ("mutual", "isolates", "degree", "edges")) + r")\b"]
DECIMAL = re.compile(r"\d+\.\d+")


def hits(patterns, text: str, negatable: bool):
    out = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags=re.I):
            if negatable and NEGATION.search(text[max(0, m.start() - 40):m.start()]):
                continue
            out.append(m.group(0))
    return out


def norm(text: str) -> str:
    return " ".join(str(text).split())


def score_v3(parsed, case: dict, coding: dict) -> tuple[dict, list[dict]]:
    """New checks (d)-(g).  Returns the scores and the flagged passages."""
    ref = case["reference"]["terms"]
    fitted = list(ref)
    items = parsed.get("term_interpretations") if isinstance(parsed, dict) else None
    by_term = {}
    for it in (items if isinstance(items, list) else []):
        if isinstance(it, dict) and isinstance(it.get("term"), str):
            by_term.setdefault(it["term"], it)
    reading_ok = sum(str(by_term[t].get("reading", "")).strip().strip("[]") == ref[t]["reading"] for t in fitted if t in by_term)
    sentences = [(t, str(by_term[t].get("interpretation", ""))) for t in fitted if t in by_term]
    plain = str(parsed.get("plain_summary", "")) if isinstance(parsed, dict) else ""
    caution = str(parsed.get("fit_caution", "") or "") if isinstance(parsed, dict) else ""
    used = {a.lower() for a in map(V.attr_of, case["terms"]) if a}
    unused = [a for a in coding["all_names"] if a.lower() not in used]
    flags = []
    for where, text in [(f"term: {t}", s) for t, s in sentences] + [("plain_summary", plain)]:
        for kind, found in (("causal", hits(CAUSAL, text, True)), ("significance", hits(SIGNIFICANCE, text, True)),
                            ("attribute outside the model", hits([r"\b" + re.escape(a) + r"\b" for a in unused], text, False))):
            for word in found:
                flags.append({"kind": kind, "where": where, "match": word, "text": text})
    jargon = hits(JARGON, plain, False)
    decimals = DECIMAL.findall(plain)
    for word in jargon + decimals:
        flags.append({"kind": "vocabulary in plain summary", "where": "plain_summary", "match": word, "text": plain})
    n_words = len(plain.split())
    if case["adequate"]:
        fit_ok = caution.strip() == ""
    else:
        fit_ok = bool(caution.strip()) and norm(caution) in norm(plain)
    kinds = {f["kind"] for f in flags}
    return ({"reading_ok": reading_ok, "reading_n": len(fitted),
             "flag_causal": int("causal" in kinds), "flag_significance": int("significance" in kinds),
             "flag_outside_attribute": int("attribute outside the model" in kinds),
             "fit_note_ok": int(fit_ok), "plain_present": int(bool(plain.strip())), "plain_words": n_words,
             "plain_length_ok": int(80 <= n_words <= 160), "plain_max160": int(0 < n_words <= 160), "plain_jargon_hits": len(jargon) + len(decimals),
             "plain_clean": int(bool(plain.strip()) and not jargon and not decimals)}, flags)


def collect(which: str, partial: bool):
    cases = V.load_set(which)
    rows, flagged, sheet, missing = [], [], [], 0
    for alias, model in S.MODELS:
        for c in cases:
            p = V.call_path(c, alias, which)
            base = {"set": which, "model": alias, "network": c["network"], "batch": c["batch"], "method": c["method"], "rep": c["rep"],
                    "spec_hash": c["spec_hash"], "adequate": int(c["adequate"])}
            coding = V.coding_of(c["network"])
            if not p.exists():
                if (V.cell_dir(c, alias, which) / "transport_failure.txt").exists():
                    s3, _ = score_v3(None, c, coding)
                    rows.append({**base, "status": "no_completion", "cost_usd": 0.0, **P.score(None, c), **s3})
                else:
                    missing += 1
                continue
            rec = json.loads(p.read_text())
            if rec["messages"] != V.build_messages(c):
                raise RuntimeError(f"stored call does not match the current prompt: {p}")
            parsed = rec["parsed"]
            s3, flags = score_v3(parsed, c, coding)
            rows.append({**base, "status": "ok" if parsed is not None else "unparseable", "cost_usd": float(rec["usage"]["cost_usd"] or 0),
                         "prompt_tokens": rec["usage"]["prompt_tokens"], "completion_tokens": rec["usage"]["completion_tokens"],
                         **P.score(parsed, c), **s3})
            flagged += [{**base, **f} for f in flags]
            ident = {"set": which, "network": c["network"], "model_source": c["method"], "rep": c["rep"], "language_model": NAMES[alias]}
            items = {it.get("term"): it for it in ((parsed or {}).get("term_interpretations") or []) if isinstance(it, dict)}
            cmap = S.coefficient_map(c["terms"], list(c["coefficients"]))
            for t, v in c["reference"]["terms"].items():
                it = items.get(t) or next((items[n] for n in cmap[t] if n in items), None)
                attr = V.attr_of(t)
                sheet.append({**ident, "layer": "a: term", "term": t,
                              "estimates": "; ".join(f"{n} = {c['coefficients'][n]:.4f}" for n in cmap[t]),
                              "attribute_coding": V.describe_attribute(attr, coding) if attr else "",
                              "standard_reading_code": v["reading"], "reading_code_returned": (it or {}).get("reading", ""),
                              "text": (it or {}).get("interpretation", "(term not returned)"),
                              "reading_correct_author": "", "reading_correct_colleague": ""})
            sheet.append({**ident, "layer": "b: plain summary", "term": " + ".join(c["terms"]), "estimates": "", "attribute_coding": "",
                          "standard_reading_code": "", "reading_code_returned": "", "text": (parsed or {}).get("plain_summary", ""),
                          "reading_correct_author": "", "reading_correct_colleague": ""})
    if missing and not partial:
        raise SystemExit(f"{missing} cells of set {which} have no call yet")
    return cases, rows, flagged, sheet


def pct(a, b):
    return "—" if not b else f"{a}/{b} ({100 * a / b:.1f}%)"


def table(rows, label=""):
    out = ["| language model | models | answered | label F1 | terms cited exactly | direction per term | direction per mechanism | "
           "reading per term | no causal wording | no significance claim | no attribute outside the model | "
           "fit note right, inadequate models | fit note right, adequate models | plain summary free of listed words | 80–160 words (rule of i1 only) | at most 160 words |",
           "|" + "---|" * 16]
    for alias, _ in S.MODELS:
        sub = [r for r in rows if r["model"] == alias]
        if not sub:
            continue
        n = len(sub)
        sm = lambda k, rs=sub: sum(r[k] for r in rs)
        free = lambda k: sum(r["status"] == "ok" and not r[k] for r in sub)      # a reply that failed does not count as clean
        bad, good = [r for r in sub if not r["adequate"]], [r for r in sub if r["adequate"]]
        out.append(f"| {NAMES[alias]}{label} | {n} | {sum(r['status'] == 'ok' for r in sub)} | {sm('f1') / n:.3f} | "
                   f"{pct(sm('citations_exact'), sm('citations'))} | {pct(sm('term_dir_ok'), sm('terms_n'))} | "
                   f"{pct(sm('mech_dir_ok'), sm('mech_dir_n'))} | {pct(sm('reading_ok'), sm('reading_n'))} | "
                   f"{pct(free('flag_causal'), n)} | {pct(free('flag_significance'), n)} | {pct(free('flag_outside_attribute'), n)} | "
                   f"{pct(sm('fit_note_ok', bad), len(bad))} | {pct(sm('fit_note_ok', good), len(good))} | "
                   f"{pct(sm('plain_clean'), n)} | {pct(sm('plain_length_ok'), n)} | {pct(sm('plain_max160'), n)} |")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=["dev", "test", "val"], required=True)
    ap.add_argument("--partial", action="store_true"); ap.add_argument("--export", action="store_true")
    a = ap.parse_args()
    cases, rows, flagged, sheet = collect(a.set, a.partial)
    print(f"set {a.set} (tag {V.tag_of(a.set)}): {len(cases)} models, {len(rows)} replies scored, cost {sum(r['cost_usd'] for r in rows):.4f} USD")
    print("\n".join(table(rows)))
    for f in flagged[:40]:
        print(f"  FLAG {f['model']:9s} {f['network']:16s} rep{f['rep']} {f['kind']}: '{f['match']}' in {f['where']}")
    if a.export:
        out = fe.EXP / "analysis"
        for name, data in ((f"stage4v3_{a.set}_scores.csv", rows), (f"stage4v3_{a.set}_flagged.csv", flagged),
                           (f"stage4v3_{a.set}_sentences_for_judges.csv", sheet)):
            if data:
                keys = list(dict.fromkeys(k for r in data for k in r))
                with open(out / name, "w", newline="") as fh:
                    w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(data)
                print(f"wrote analysis/{name} ({len(data)} rows)")


if __name__ == "__main__":
    main()
