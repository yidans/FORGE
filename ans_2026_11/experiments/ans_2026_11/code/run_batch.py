#!/usr/bin/env python3
"""Evaluate many specifications in parallel (exhaustive oracle or a random sample).

  run_batch.py NETWORK --all                 every compatible specification
  run_batch.py NETWORK --random N --seed S   N random compatible specifications
  options: --workers W  --namespace search|eval  --shard i/n
Results go to the shared cache; a one-line-per-spec table is written to
analysis/batch_<network>_<tag>.jsonl.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("network")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--random", type=int, default=0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--namespace", default="search")
    ap.add_argument("--shard", default="0/1")
    args = ap.parse_args()

    sp = fe.space(args.network)
    if args.all:
        specs = sp.enumerate()
        tag = "all"
    else:
        rng = random.Random(args.seed)
        seen, specs = set(), []
        while len(specs) < args.random:
            s = sp.random_spec(rng)
            if sp.key(s) not in seen:
                seen.add(sp.key(s))
                specs.append(s)
        tag = f"random{args.random}_s{args.seed}"
    i, n = (int(x) for x in args.shard.split("/"))
    specs = [s for j, s in enumerate(sorted(specs, key=sp.key)) if j % n == i]
    print(f"{args.network}: {len(specs)} specifications, {args.workers} workers", flush=True)

    out_path = fe.EXP / "analysis" / f"batch_{args.network}_{tag}{'' if n == 1 else f'_shard{i}of{n}'}.jsonl"
    started = time.time()
    done = 0
    with out_path.open("w") as out, concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
        futures = {pool.submit(fe.evaluate, args.network, s, args.namespace): s for s in specs}
        for fut in concurrent.futures.as_completed(futures):
            r = fut.result()
            row = {k: r.get(k) for k in ("spec_hash", "terms", "status", "eligible", "q", "rms", "q95", "q_legacy",
                                         "converged", "max_abs_t", "sa_runs", "pbic", "density_abs_rel_error",
                                         "zero_sd_mismatch_bins", "runtime_seconds", "cached")}
            out.write(json.dumps(row) + "\n")
            out.flush()
            done += 1
            if done % 25 == 0 or done == len(specs):
                print(f"  {done}/{len(specs)}  elapsed {time.time() - started:.0f}s", flush=True)


if __name__ == "__main__":
    main()
