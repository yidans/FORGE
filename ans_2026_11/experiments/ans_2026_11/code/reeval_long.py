#!/usr/bin/env python3
"""Evaluation version S_eval-L (PROTOCOL section 2b): re-estimation with longer MCMC, two seed blocks.

Same worker, same convergence loop and same GOF as S_eval.  What differs: the MCMC lengths (LONG below),
the density-runaway guard, and one wall-clock limit for every network.  A model is usable only if it is
usable under both seed blocks (s1 = the S_eval seeds, s2 = an independent block).  Results are cached
under their own protocol ids (ans-p5-evalL-s1 / -s2); the search cache and the S_eval cache are untouched.
Everything in this evaluation version runs on CARC (one environment for all networks).

  # reported models (adequacy-then-BIC order) and best-q models of every finished run
  reeval_long.py --label s1 --tags main,dev --networks a,b,c --workers 38
  # reference models listed in a JSON file: [{"network": ..., "name": ..., "terms": [...]}, ...]
  reeval_long.py --label s1 --refs data/reference_models.json --workers 4
  # other model lists in the same format, written to reeval_long_refs_<label>_<suffix>.jsonl (added 2026-11-17)
  reeval_long.py --label s1 --refs data/large_reduction_models.json --suffix largered --workers 16
  # every compatible specification of one network (oracle), optionally one shard of n
  reeval_long.py --label s1 --exhaustive florentine --shard 0/4 --workers 38

Output (one line per model): analysis/reeval_long_<label>.jsonl, analysis/reeval_long_refs_<label>.jsonl,
analysis/exhaustive_long_<network>_<label>.jsonl
"""
import argparse, concurrent.futures, glob, json, os, sys, time
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
MAIN_PROTOCOL = "ans-p5"
# MCMC lengths: those config.json already defines for the "large" class (16x the SA interval and burn-in of
# the small class, 20x for the simulations), plus four times as many phase-3 samples.  Fixed on 2026-11-12
# before the first long run was submitted.
LONG = {
    "sa": {"interval": 16384, "burnin": 262144, "phase3_n": 4000},
    "density": {"interval": 20000, "burnin": 2000000},
    "gof": {"interval": 20000, "burnin": 2000000},
    # one limit for every network: 12 h per model and seed block (forge_eval multiplies by the 5 GOF sets)
    "timeout_seconds": {"small": 8640, "large": 8640},
    # ergm's own MCMLE default: stop when the edge count passes max(10000, exp(3) x observed edges)
    "density_guard": {"factor": 20.085536923187668, "min_edges": 10000},
}
LIMIT_HOURS = LONG["timeout_seconds"]["small"] * 5 / 3600

ap = argparse.ArgumentParser()
ap.add_argument("--label", required=True, choices=["s1", "s2"])
ap.add_argument("--networks", default="")
ap.add_argument("--tags", default="main")
ap.add_argument("--refs", default=None)
ap.add_argument("--exhaustive", default=None)
ap.add_argument("--shard", default="0/1")
ap.add_argument("--workers", type=int, default=8)
ap.add_argument("--redo-status", default="", help="comma-separated statuses whose earlier rows do not count as done (used once, 2026-11-14, "
                "for CRASH rows caused by out-of-memory kills; the new row is written to the --suffix file and supersedes the old one)")
ap.add_argument("--budgets", default="", help="numbers of fits b at which the reported model is taken, e.g. 25,50 or 1-50 "
                "(default: report_budgets of config.json; added 2026-11-16 for the budget comparison, evaluation settings unchanged)")
ap.add_argument("--kinds", default="6c,bestq", help="which model of a run at b: 6c (reported model), bestq (smallest search-time q)")
ap.add_argument("--methods", default="", help="comma-separated methods (default: every method found under the tags)")
ap.add_argument("--dry-run", action="store_true", help="print the number of models to evaluate and stop")
ap.add_argument("--suffix", default="", help="write to reeval_long_<label>_<suffix>.jsonl (later additions; avoids two jobs appending to one file)")
a = ap.parse_args()

base = json.loads((EXP / "config.json").read_text())
assert base["protocol_id"] == MAIN_PROTOCOL
override = dict(LONG, protocol_id=f"{MAIN_PROTOCOL}-evalL-{a.label}",
                seed_base=base["seed_base"] + (0 if a.label == "s1" else 1_000_000_000))
os.environ["FORGE_CONFIG_OVERRIDE"] = json.dumps(override)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402  (reads the override at import)
from analyze import reported  # noqa: E402


def best_q_model(steps, b):
    elig = [s for s in steps[:b] if s.get("eligible") and s.get("q") is not None]
    return min(elig, key=lambda s: (s["q"], len(s["terms"]))) if elig else None


def budget_list(text):
    out = []
    for part in filter(None, text.split(",")):
        lo, _, hi = part.partition("-")
        out += list(range(int(lo), int(hi or lo) + 1))
    return out


KINDS = a.kinds.split(",")
METHODS = set(filter(None, a.methods.split(",")))
todo = {}   # (network, spec_hash) -> {"terms": [...], "why": set()}
if a.refs:
    out_path = EXP / "analysis" / (f"reeval_long_refs_{a.label}" + (f"_{a.suffix}" if a.suffix else "") + ".jsonl")   # suffix: 2026-11-17
    for ref in json.loads((EXP / a.refs).read_text()):
        sp = fe.space(ref["network"])
        sp.max_terms = 10 ** 6            # reference models may exceed the search cap; all other rules apply
        ordered, error = sp.normalize(ref["terms"])
        if error:
            print(f"SKIP {ref['network']} {ref['name']}: {error}", flush=True)
            continue
        todo[(ref["network"], sp.spec_hash(ordered))] = {"terms": ordered, "why": {ref["name"]}}
elif a.exhaustive:
    i, n = (int(x) for x in a.shard.split("/"))
    out_path = EXP / "analysis" / (f"exhaustive_long_{a.exhaustive}_{a.label}" + (f"_{i}of{n}" if n > 1 else "") + ".jsonl")
    sp = fe.space(a.exhaustive)
    for terms in sp.enumerate():
        h = sp.spec_hash(terms)
        if int(h, 16) % n == i:
            todo[(a.exhaustive, h)] = {"terms": terms, "why": {"exhaustive"}}
else:
    out_path = EXP / "analysis" / (f"reeval_long_{a.label}" + (f"_{a.suffix}" if a.suffix else "") + ".jsonl")
    for tag in a.tags.split(","):
        for net in a.networks.split(","):
            cls = base["networks"].get(net, {}).get("class", "small")
            for p in glob.glob(str(EXP / "runs" / MAIN_PROTOCOL / tag / net / "*" / "rep*" / "trajectory.jsonl")):
                P = Path(p)
                if not (P.parent / "summary.json").exists() or (METHODS and P.parts[-3] not in METHODS):
                    continue
                steps = [json.loads(l) for l in P.open()]
                for b in (budget_list(a.budgets) or base["report_budgets"][cls]):
                    if b > len(steps) and b not in base["report_budgets"][cls]:
                        continue                  # the run has no fit beyond len(steps): same model as at its last fit
                    for kind, s in (("6c", reported(steps, b)), ("bestq", best_q_model(steps, b))):
                        if s and kind in KINDS:
                            e = todo.setdefault((net, s["spec_hash"]), {"terms": s["terms"], "why": set()})
                            e["why"].add(f"{P.parts[-3]}@{b}:{kind}")

done = set()
redo = set(filter(None, a.redo_status.split(",")))
for prior in ([out_path] if (a.refs or a.exhaustive) else sorted((EXP / "analysis").glob(f"reeval_long_{a.label}*.jsonl"))):
    if prior.exists():
        done |= {(r["network"], r["spec_hash"]) for r in map(json.loads, prior.open())
                 if r["status"] not in redo or prior == out_path}
todo = {k: v for k, v in todo.items() if k not in done}
print(f"{fe.CONFIG['protocol_id']}: {len(todo)} models to evaluate ({len(done)} already in {out_path.name}), "
      f"{a.workers} workers, limit {LIMIT_HOURS:.0f} h per model", flush=True)
if a.dry_run:
    import collections
    print("dry run:", sorted(collections.Counter(net for net, _ in todo).items()))
    sys.exit(0)
keep = ("status", "eligible", "adequate", "gof_p", "gof_p_values", "q", "rms", "q95", "bic", "loglik", "n_parameters",
        "converged", "converged_strict", "max_abs_t", "sa_runs", "density_abs_rel_error", "runtime_seconds",
        "coefficients", "standard_errors", "stage_reached", "error")
t0 = time.time()
with out_path.open("a") as out, concurrent.futures.ThreadPoolExecutor(a.workers) as pool:
    futs = {pool.submit(fe.evaluate, net, v["terms"], "eval"): (net, h, v) for (net, h), v in todo.items()}
    for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
        net, h, v = futs[fut]
        try:
            r = fut.result()
        except Exception as exc:   # never lose the rest of a long job to one bad cell
            r = {"status": "DRIVER_ERROR", "eligible": False, "error": repr(exc)[:300]}
        out.write(json.dumps({"network": net, "spec_hash": h, "terms": v["terms"], "label": a.label,
                              "why": sorted(v["why"]), **{k: r.get(k) for k in keep},
                              "q_sets": [g.get("q") for g in (r.get("gof_sets") or [])]}) + "\n")
        out.flush()
        if len(futs) <= 400 or i % 50 == 0 or i == len(futs):
            print(f"  {i}/{len(futs)} {time.time() - t0:.0f}s {net} {r.get('status')} |t|={r.get('max_abs_t')}", flush=True)
print(f"=== done {out_path.name} {time.time() - t0:.0f}s", flush=True)
