#!/usr/bin/env python3
"""Independent re-evaluation (S_eval) of every model that enters a reported comparison.

  reeval.py --tags main --networks a,b,c --budgets 7,12 --workers 30 [--methods m1,m2]

For every finished run and every budget b, two models are re-evaluated in the "eval" namespace
(independent refit, five disjoint sets of 100 simulations, strict convergence recorded):
  * the reported model under the adequacy-then-BIC order (PROTOCOL 2/6c and 5), and
  * the eligible model with the lowest search-time max|z| ("best-q", PROTOCOL 8 as written).
The search never saw these evaluations.  Output: analysis/reeval_<protocol>_<env>.jsonl
"""
import argparse, concurrent.futures, glob, json, os, socket, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported


def best_q_model(steps, b):
    elig = [s for s in steps[:b] if s.get("eligible") and s.get("q") is not None]
    return min(elig, key=lambda s: (s["q"], len(s["terms"]))) if elig else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tags", required=True); ap.add_argument("--networks", required=True)
    ap.add_argument("--budgets", default="7,12"); ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--methods", default=None); ap.add_argument("--env", default=None)
    a = ap.parse_args()
    budgets = [int(x) for x in a.budgets.split(",")]
    methods = set(a.methods.split(",")) if a.methods else None
    root = fe.EXP / "runs" / fe.CONFIG["protocol_id"]
    todo = {}
    for tag in a.tags.split(","):
        for net in a.networks.split(","):
            for p in glob.glob(str(root / tag / net / "*" / "rep*" / "trajectory.jsonl")):
                P = Path(p)
                if not (P.parent / "summary.json").exists() or (methods and P.parts[-3] not in methods):
                    continue
                steps = [json.loads(l) for l in P.open()]
                for b in budgets:
                    for m in (reported(steps, b), best_q_model(steps, b)):
                        if m:
                            todo[(net, m["spec_hash"])] = m["terms"]
    env = a.env or ("carc" if "hpc" in socket.gethostname() or os.environ.get("SLURM_JOB_ID") else "laptop")
    out_path = fe.EXP / "analysis" / f"reeval_{fe.CONFIG['protocol_id']}_{env}.jsonl"
    done = set()
    if out_path.exists():
        done = {(r["network"], r["spec_hash"]) for r in map(json.loads, out_path.open())}
    todo = {k: v for k, v in todo.items() if k not in done}
    print(f"{len(todo)} models to re-evaluate ({len(done)} already done), {a.workers} workers", flush=True)
    t0 = time.time()
    keep = ("status", "eligible", "adequate", "gof_p", "gof_p_values", "q", "rms", "q95", "bic", "loglik", "n_parameters",
            "converged", "converged_strict", "max_abs_t", "sa_runs", "density_abs_rel_error", "runtime_seconds",
            "coefficients", "standard_errors")
    with out_path.open("a") as out, concurrent.futures.ThreadPoolExecutor(a.workers) as pool:
        futs = {pool.submit(fe.evaluate, net, terms, "eval"): (net, h, terms) for (net, h), terms in todo.items()}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            net, h, terms = futs[fut]
            r = fut.result()
            row = {"network": net, "spec_hash": h, "terms": terms, **{k: r.get(k) for k in keep},
                   "q_sets": [g.get("q") for g in (r.get("gof_sets") or [])]}
            out.write(json.dumps(row) + "\n"); out.flush()
            if i % 20 == 0 or i == len(futs):
                print(f"  {i}/{len(futs)}  {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
