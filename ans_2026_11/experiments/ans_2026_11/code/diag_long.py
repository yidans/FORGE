#!/usr/bin/env python3
"""Diagnostic re-estimation with longer MCMC (post hoc; does not change any main result).

Question: when a reported model was unusable under S_eval (not converged, or simulated density
off by more than 25%), is that because the estimation was too short, or because the model is
close to degenerate on that network?

Every reported model (adequacy-then-BIC order, b = 7 and 12) of every method on the given
networks is re-estimated with the settings below, twice: label "s1" uses the S_eval seeds,
label "s2" an independent seed block.  Same worker, same convergence loop and same GOF as
S_eval; only the MCMC lengths (and the timeout) differ.  Results live under their own protocol
id, so nothing in the main cache is touched.

  python3 code/diag_long.py --label s1 --networks uk_faculty,faux_dixon,faux_magnolia --workers 38
Output: analysis/diag_long_<label>.jsonl
"""
import argparse, concurrent.futures, glob, json, os, sys, time
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
MAIN_PROTOCOL = "ans-p5"
METHODS = ["forge3", "llm_rand", "stepwise", "hill_null", "rand_rand", "random", "tpe"]
# MCMC lengths: those already defined in config.json for the "large" class (16x the SA interval and
# burn-in of the small class, 20x for the simulations), plus four times as many phase-3 samples.
LONG = {
    "sa": {"interval": 16384, "burnin": 262144, "phase3_n": 4000},
    "density": {"interval": 20000, "burnin": 2000000},
    "gof": {"interval": 20000, "burnin": 2000000},
    "timeout_seconds": {"small": 21600},
}

ap = argparse.ArgumentParser()
ap.add_argument("--label", required=True, choices=["s1", "s2"])
ap.add_argument("--networks", required=True)
ap.add_argument("--workers", type=int, default=8)
ap.add_argument("--tag", default="main")
a = ap.parse_args()

base = json.loads((EXP / "config.json").read_text())
assert base["protocol_id"] == MAIN_PROTOCOL
override = dict(LONG, protocol_id=f"{MAIN_PROTOCOL}-diaglong-{a.label}",
                seed_base=base["seed_base"] + (0 if a.label == "s1" else 1_000_000_000))
os.environ["FORGE_CONFIG_OVERRIDE"] = json.dumps(override)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402  (reads the override at import)
from analyze import reported  # noqa: E402

todo = {}
for net in a.networks.split(","):
    for m in METHODS:
        for p in glob.glob(str(EXP / "runs" / MAIN_PROTOCOL / a.tag / net / m / "rep*" / "trajectory.jsonl")):
            P = Path(p)
            if not (P.parent / "summary.json").exists():
                continue
            steps = [json.loads(l) for l in P.open()]
            for b in (7, 12):
                s = reported(steps, b)
                if s:
                    e = todo.setdefault((net, s["spec_hash"]), {"terms": s["terms"], "reported_by": set()})
                    e["reported_by"].add(f"{m}@{b}")

out_path = EXP / "analysis" / f"diag_long_{a.label}.jsonl"
done = {(r["network"], r["spec_hash"]) for r in map(json.loads, out_path.open())} if out_path.exists() else set()
todo = {k: v for k, v in todo.items() if k not in done}
print(f"{fe.CONFIG['protocol_id']}: {len(todo)} models to re-estimate ({len(done)} done), {a.workers} workers", flush=True)
keep = ("status", "eligible", "adequate", "gof_p", "gof_p_values", "q", "rms", "bic", "loglik", "n_parameters", "converged",
        "converged_strict", "max_abs_t", "sa_runs", "density_abs_rel_error", "runtime_seconds", "coefficients",
        "standard_errors", "stage_reached")
t0 = time.time()
with out_path.open("a") as out, concurrent.futures.ThreadPoolExecutor(a.workers) as pool:
    futs = {pool.submit(fe.evaluate, net, v["terms"], "eval"): (net, h, v) for (net, h), v in todo.items()}
    for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
        net, h, v = futs[fut]
        r = fut.result()
        out.write(json.dumps({"network": net, "spec_hash": h, "terms": v["terms"], "label": a.label,
                              "reported_by": sorted(v["reported_by"]), **{k: r.get(k) for k in keep},
                              "q_sets": [g.get("q") for g in (r.get("gof_sets") or [])]}) + "\n")
        out.flush()
        print(f"  {i}/{len(futs)} {time.time() - t0:.0f}s {net} {r.get('status')} |t|={r.get('max_abs_t')}", flush=True)
