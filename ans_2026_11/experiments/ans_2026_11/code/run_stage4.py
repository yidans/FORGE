#!/usr/bin/env python3
"""Stage IV (post-fit interpretation) evaluation.  PROTOCOL change log 2026-11-24 19:45 (post hoc addition).

  run_stage4.py --dry-run      list the cases, check the term-to-coefficient mapping, no call
  run_stage4.py --trial        the 5 trial calls (first model of the first 3 networks with GPT-5.4,
                               first model of the first 2 networks with Sonnet 5.5)
  run_stage4.py --all          every case with both language models (calls already made are replayed, not repeated)
  ... --version v2             Stage IV v2 (PROTOCOL change log 2026-11-24 20:00): the v1 prompt plus two fixed definitions
                               (direction = sign of the coefficient; reading of the geometrically weighted degree terms).
                               Default is v1, whose prompt and calls are kept unchanged.

A case is a model Forge reports after 12 fits on a test network (first or second batch), usable under S_eval-L,
once per distinct model per network, with at least one term other than `edges`.  Nothing is fitted here and no
frozen file is touched: the language model only reads the terms and the stored coefficient estimates (seed block s1).

Calls go through llm.chat_json (same settings and log format as every other call) and are written to
runs/<protocol>/stage4/<network>/<gpt54|sonnet55>/rep<k>/llm_calls/0_stage4.json, k = the first run that reported
the model (v2: stage4v2/.../0_stage4v2.json).  Scoring is in report_stage4.py.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import report as R  # noqa: E402
from analyze import reported  # noqa: E402

MODELS = [("gpt54", "openai/gpt-5.4"), ("sonnet55", "anthropic/claude-sonnet-5.5")]
B_MAIN = 12
VERSIONS = {"v1": {"tag": "stage4", "ledger": "stage4_ledger_2026-11-24.txt"},
            "v2": {"tag": "stage4v2", "ledger": "stage4v2_ledger_2026-11-24.txt"}}
# v2 = v1 + this block, inserted before "Return exactly:" (PROTOCOL change log 2026-11-24 20:00, point 1). Not to be edited.
V2_RULES = """
Definitions fixed for this version:
- Direction always means the sign of the coefficient, not the direction of the substantive effect: increase = positive, decrease = negative, mixed = coefficients of both signs (within one term, or across the terms cited for one mechanism), unclear = the sign cannot be determined.
- Fixed reading of gwdegree, gwidegree and gwodegree (decay fixed): a positive coefficient means a more even degree distribution (ties tend to go to actors with low degree); a negative coefficient means a more concentrated degree distribution (ties tend to go to actors that already have high degree) (Hunter 2007; Levy 2016). Use this reading in the sentence for such a term; gwidegree refers to incoming ties, gwodegree to outgoing ties.
"""
CAP_USD = "3"
SEED_OFFSET = 400000

# label -> term families (PROTOCOL change log 2026-11-24, point 3; first six = CLASS of rq4_overlap.py)
LABELS = {
    "reciprocity": ("mutual",),
    "closure": ("gwesp", "dgwesp", "ttriple", "ctriple"),
    "two_path": ("gwdsp", "twopath"),
    "homophily": ("nodematch", "nodemix", "absdiff"),
    "actor_attribute": ("nodefactor", "nodeifactor", "nodeofactor", "nodecov", "nodeicov", "nodeocov"),
    "degree": ("gwdegree", "gwidegree", "gwodegree", "degree", "idegree", "odegree", "isolates"),
    "dyadic_covariate": ("edgecov",),
}
FAMILY_LABEL = {fam: label for label, fams in LABELS.items() for fam in fams}
GW_NAME = {"gwesp": "gwesp", "dgwesp": "gwesp", "gwdsp": "gwdsp", "dgwdsp": "gwdsp",
           "gwdegree": "gwdeg", "gwidegree": "gwideg", "gwodegree": "gwodeg"}


def family(term: str) -> str:
    return term.split("(")[0]


def owns(term: str, name: str) -> bool:
    """Does the coefficient `name` (as ergm names it) belong to the model term `term`?"""
    fam = family(term)
    if fam in GW_NAME:
        base = GW_NAME[fam]
        decay = float(re.search(r"decay\s*=\s*([0-9.]+)", term).group(1))
        if not name.startswith(base + ".") or ".fixed." not in name:
            return False
        head, tail = name[len(base) + 1:].rsplit("fixed.", 1)
        if float(tail) != decay:
            return False
        kind = head.strip(".")                      # "" (undirected) or OTP / ITP / ISP / OSP
        asked = re.search(r'type\s*=\s*"(\w+)"', term)
        return kind == asked.group(1) if asked else kind in ("", "OTP")
    if fam in ("degree", "idegree", "odegree"):
        return name.startswith(fam) and name[len(fam):].isdigit()
    if '"' in term:
        attr = term.split('"')[1]
        base = "mix" if fam == "nodemix" else fam
        return name == f"{base}.{attr}" or name.startswith(f"{base}.{attr}.")
    return name == fam


def coefficient_map(terms: list[str], names: list[str]) -> dict[str, list[str]]:
    out = {t: [n for n in names if owns(t, n)] for t in terms}
    for n in names:
        owners = [t for t in terms if n in out[t]]
        if len(owners) != 1:
            raise RuntimeError(f"coefficient {n!r} belongs to {len(owners)} terms: {owners} (terms {terms})")
    for t in terms:
        if not out[t]:
            raise RuntimeError(f"term {t!r} has no coefficient among {names}")
    return out


def reference(terms: list[str], coefs: dict[str, float]) -> dict:
    """The answer key, derived mechanically from the terms and the estimates given to the language model."""
    cmap = coefficient_map(terms, list(coefs))
    per_term, by_label = {}, {}
    for t in terms:
        if t == "edges":
            continue
        vals = [coefs[n] for n in cmap[t]]
        direction = "increase" if all(v > 0 for v in vals) else "decrease" if all(v < 0 for v in vals) else "mixed"
        label = FAMILY_LABEL[family(t)]
        per_term[t] = {"label": label, "direction": direction, "coefficients": cmap[t]}
        by_label.setdefault(label, []).append(t)
    directions = {}
    for label, ts in by_label.items():
        signs = {per_term[t]["direction"] for t in ts}
        directions[label] = signs.pop() if len(signs) == 1 else "mixed"
    return {"terms": per_term, "mechanisms": sorted(by_label), "directions": directions, "terms_by_mechanism": by_label}


def load_cases() -> list[dict]:
    rep = R.Report("long")
    batch2 = json.loads((fe.EXP / "data" / "batch2_networks.json").read_text())["networks"]
    cases = []
    for net in R.TEST + batch2:
        ctx = json.loads((fe.EXP / "data" / "contexts" / f"{net}.json").read_text())
        seen: dict[str, dict] = {}
        for i, steps in enumerate(R.load_runs(net, R.FORGE), 1):
            model = reported(steps, B_MAIN)
            if model is not None:
                seen.setdefault(model["spec_hash"], {"model": model, "runs": []})["runs"].append(i)
        for h, g in sorted(seen.items(), key=lambda kv: kv[1]["runs"][0]):
            v = rep.view(net, g["model"])
            terms = list(g["model"]["terms"])
            if not v or not v["eligible"] or not [t for t in terms if t != "edges"]:
                continue
            pair = rep.long[(net, h)]
            coefs = {k: float(x) for k, x in pair["s1"]["coefficients"].items()}
            coefs2 = {k: float(x) for k, x in pair["s2"]["coefficients"].items()}
            cases.append({
                "index": len(cases), "network": net, "batch": 2 if net in batch2 else 1, "spec_hash": h,
                "runs": g["runs"], "rep": g["runs"][0], "terms": terms, "coefficients": coefs,
                "sign_differs_in_s2": sorted(k for k in coefs if (coefs[k] > 0) != (coefs2.get(k, coefs[k]) > 0)),
                "directed": bool(ctx["basic"]["directed"]), "adequate": bool(v["adequate"]), "gof_max_abs_z": v["q"],
                "domain_description": ctx["domain_description"],
            })
    for c in cases:
        c["reference"] = reference(c["terms"], c["coefficients"])
    return cases


def build_messages(case: dict, version: str = "v1") -> list[dict]:
    terms = "\n".join(f"- {t}" for t in case["terms"])
    coefs = "\n".join(f"- {name} = {value:.4f}" for name, value in case["coefficients"].items())
    labels = "\n".join(f"- {label}: {', '.join(fams[:-1]) + (', or ' if len(fams) > 2 else ' or ') + fams[-1] if len(fams) > 1 else fams[0] + ' only'}"
                       for label, fams in LABELS.items())
    system = ("You are Forge Stage IV, a post-hoc ERGM interpretation component. "
              "Use only the supplied fitted terms and coefficient estimates. Do not invent mechanisms, "
              "terms, statistical significance, or causal claims. Return one valid JSON object only.")
    user = f'''Network: {case["network"]}
Informal domain description Q: {case["domain_description"]}
Directed: {"yes" if case["directed"] else "no"}
Model adequate under the goodness-of-fit check: {case["adequate"]}
Final GOF max |z|: {case["gof_max_abs_z"]:.2f}

Exact fitted terms:
{terms}

Exact fitted coefficient estimates:
{coefs}

Evaluated labels and their only admissible supporting term families:
{labels}

Identify only mechanisms supported by at least one fitted term. For every identified
mechanism, cite exact supplied term strings and report the coefficient direction as
increase, decrease, mixed, or unclear. Give every fitted term other than edges exactly one
entry in term_interpretations, with one plain-language sentence on what the estimate says.
Provide a cautious non-causal synthesis. Explicitly note poor GOF when the model is not adequate.
{V2_RULES if version == "v2" else ""}
Return exactly:
{{"mechanisms":[{{"label":"{'|'.join(LABELS)}","terms":["exact fitted term"],"direction":"increase|decrease|mixed|unclear"}}],"term_interpretations":[{{"term":"exact fitted term","mechanism_labels":["allowed label"],"direction":"increase|decrease|mixed|unclear","interpretation":"one sentence"}}],"summary":"short grounded synthesis","limitations":["specific limitation"]}}'''
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


def cell_dir(case: dict, alias: str, version: str = "v1") -> Path:
    return fe.EXP / "runs" / fe.CONFIG["protocol_id"] / VERSIONS[version]["tag"] / case["network"] / alias / f"rep{case['rep']}"


def call_path(case: dict, alias: str, version: str = "v1") -> Path:
    return cell_dir(case, alias, version) / "llm_calls" / f"0_{VERSIONS[version]['tag']}.json"


def run_cell(case: dict, alias: str, model: str, version: str = "v1") -> str:
    import llm
    d = cell_dir(case, alias, version)
    d.mkdir(parents=True, exist_ok=True)
    (d / "case.json").write_text(json.dumps(case, indent=1))
    try:
        rec = llm.chat_json(build_messages(case, version), call_path(case, alias, version),
                            seed=fe.CONFIG["seed_base"] + SEED_OFFSET + case["index"], model=model)
    except llm.TransportFailure as err:
        (d / "transport_failure.txt").write_text(str(err))
        return f"{alias:9s} {case['network']:22s} rep{case['rep']}  TRANSPORT FAILURE"
    u = rec["usage"]
    return (f"{alias:9s} {case['network']:22s} rep{case['rep']}  {'parsed' if rec['parsed'] is not None else 'UNPARSEABLE'}  "
            f"tokens {u['prompt_tokens']}+{u['completion_tokens']}  ${float(u['cost_usd'] or 0):.4f}  {rec['seconds']:.0f}s")


def main() -> None:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true"); g.add_argument("--trial", action="store_true"); g.add_argument("--all", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--version", choices=list(VERSIONS), default="v1")
    ap.add_argument("--show-prompt", type=int, default=None, help="with --dry-run: print the prompt of this case index")
    a = ap.parse_args()
    cases = load_cases()
    first = {}
    for c in cases:
        first.setdefault(c["network"], c)
    firsts = list(first.values())
    if a.dry_run:
        print(f"{len(cases)} cases on {len(first)} networks; {sum(len(c['reference']['terms']) for c in cases)} terms other than edges")
        for c in cases:
            done = [alias for alias, _ in MODELS if call_path(c, alias, a.version).exists()]
            print(f"{c['index']:3d} {c['network']:22s} rep{c['rep']} runs {c['runs']} {'adequate' if c['adequate'] else 'usable  '} "
                  f"terms {len(c['terms'])} labels {','.join(c['reference']['mechanisms'])}"
                  + (f"  sign differs in s2: {c['sign_differs_in_s2']}" if c["sign_differs_in_s2"] else "") + (f"  done {done}" if done else ""))
        if a.show_prompt is not None:
            for m in build_messages(cases[a.show_prompt], a.version):
                print(f"\n[{m['role']}]\n{m['content']}")
            print("\n[reference]\n" + json.dumps(cases[a.show_prompt]["reference"], indent=1))
        return
    os.environ.setdefault("FORGE_LLM_LEDGER", str(fe.EXP / "logs" / VERSIONS[a.version]["ledger"]))
    os.environ.setdefault("FORGE_LLM_BUDGET_USD", CAP_USD)
    if a.trial:
        todo = [(c, *MODELS[0], a.version) for c in firsts[:3]] + [(c, *MODELS[1], a.version) for c in firsts[:2]]
    else:
        todo = [(c, alias, model, a.version) for alias, model in MODELS for c in cases]
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        for line in pool.map(lambda t: run_cell(*t), todo):
            print(line, flush=True)
    spent = sum(float(x) for x in Path(os.environ["FORGE_LLM_LEDGER"]).read_text().split())
    print(f"ledger: {spent:.4f} USD over all Stage IV {a.version} calls so far (cap {os.environ['FORGE_LLM_BUDGET_USD']})")


if __name__ == "__main__":
    main()
