#!/usr/bin/env python3
"""Run search methods under a fit budget.

  run_search.py --networks kapferer,florentine --methods random,tpe --reps 5 --budget 50 --workers 6

One job = (network, method, rep). Jobs are independent and resumable: a finished
job (summary.json present) is skipped. Evaluations are shared through the cache.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import shutil
import sys
import time
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import methods  # noqa: E402

RUNS = fe.EXP / "runs" / fe.CONFIG["protocol_id"]


def job_seed(network: str, method: str, rep: int) -> int:
    return int(hashlib.sha1(f"{network}|{method}|{rep}".encode()).hexdigest()[:8], 16)


def run_job(network: str, method: str, rep: int, budget: int, tag: str) -> dict:
    out = RUNS / tag / network / method / f"rep{rep}"
    if (out / "summary.json").exists():
        return json.loads((out / "summary.json").read_text())
    if out.exists():
        # incomplete earlier attempt: keep logged LLM calls (they are replayed), restart the trajectory
        (out / "trajectory.jsonl").unlink(missing_ok=True)
    run = methods.Run(network, method, rep, budget, out)
    try:
        return methods.run_method(method, run, job_seed(network, method, rep))
    except Exception as exc:  # keep other jobs alive; no summary.json is written, so the job is rerun next time
        (out / "error.txt").write_text(traceback.format_exc())
        (out / "summary.json").unlink(missing_ok=True)
        return {"network": network, "method": method, "rep": rep, "status": f"ERROR: {exc}", "n_fits": run.n_fits, "best": run.best}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--networks", required=True)
    ap.add_argument("--methods", required=True)
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--budget", type=int, default=50)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--tag", default="main")
    args = ap.parse_args()
    jobs = [(n, m, r) for n in args.networks.split(",") for m in args.methods.split(",") for r in range(1, args.reps + 1)]
    print(f"{len(jobs)} jobs, budget {args.budget}, {args.workers} workers", flush=True)
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        futures = {pool.submit(run_job, n, m, r, args.budget, args.tag): (n, m, r) for n, m, r in jobs}
        for fut in concurrent.futures.as_completed(futures):
            n, m, r = futures[fut]
            s = fut.result()
            best = s.get("best") or {}
            print(f"[{time.time() - t0:6.0f}s] {n:22s} {m:10s} rep{r} {s.get('status')} fits={s.get('n_fits')} "
                  f"best_q={best.get('q') and round(best['q'], 3)} llm_calls={s.get('llm_calls', 0)} "
                  f"cost=${s.get('llm_cost_usd', 0):.3f}", flush=True)


if __name__ == "__main__":
    main()
