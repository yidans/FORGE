#!/usr/bin/env python3
"""Budget-matched comparison tables, with optional independent re-evaluation (S_eval).

  analyze.py --tags dev,v1 --networks kapferer,florentine --budgets 3,7,12,25 [--reeval] [--workers 6]

For every (network, method, rep) the reported model after b fits is the best eligible
specification among the first b fits.  With --reeval each reported model is refitted
and re-simulated under S_eval (5 x 100 fresh simulations); the search never saw these.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import glob
import json
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402

RUNS = fe.EXP / "runs" / fe.CONFIG["protocol_id"]


def load_runs(tags: list[str], networks: list[str]) -> list[dict]:
    runs = []
    for tag in tags:
        for net in networks:
            for path in sorted(glob.glob(str(RUNS / tag / net / "*" / "rep*" / "trajectory.jsonl"))):
                p = Path(path)
                if not (p.parent / "summary.json").exists():
                    continue
                steps = [json.loads(line) for line in p.open()]
                summary = json.loads((p.parent / "summary.json").read_text())
                runs.append({"tag": tag, "network": net, "method": p.parent.parent.name, "rep": summary["rep"],
                             "steps": steps, "summary": summary})
    return runs


def reported(steps: list[dict], b: int) -> dict | None:
    """The reported model after b fits (None if nothing eligible yet)."""
    upto = steps[:b]
    if not upto or upto[-1]["best_hash"] is None:
        return None
    h = upto[-1]["best_hash"]
    return next(s for s in upto if s["spec_hash"] == h)


def fmt(x, nd=2):
    return "  -  " if x is None else f"{x:.{nd}f}"


def med(values):
    values = [v for v in values if v is not None]
    return st.median(values) if values else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tags", required=True)
    ap.add_argument("--networks", required=True)
    ap.add_argument("--budgets", default="3,7,12,25")
    ap.add_argument("--reeval", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--threshold", type=float, default=2.0)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    budgets = [int(b) for b in args.budgets.split(",")]
    networks = args.networks.split(",")
    runs = load_runs(args.tags.split(","), networks)

    eval_q: dict[tuple[str, str], dict] = {}
    if args.reeval:
        todo = {}
        for r in runs:
            for b in budgets:
                m = reported(r["steps"], b)
                if m:
                    todo[(r["network"], m["spec_hash"])] = m["terms"]
        print(f"re-evaluating {len(todo)} distinct reported models under S_eval", flush=True)
        with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
            futs = {pool.submit(fe.evaluate, net, terms, "eval"): (net, h) for (net, h), terms in todo.items()}
            for fut in concurrent.futures.as_completed(futs):
                eval_q[futs[fut]] = fut.result()

    rows = []
    for net in networks:
        methods = sorted({(r["tag"], r["method"]) for r in runs if r["network"] == net})
        print(f"\n=== {net}   (per budget: reps with an adequate reported model / median BIC of those / median max|z| over all reps)")
        print("method".ljust(20) + "reps " + "".join(f"| b={b:<3d} adq    BIC     q  " for b in budgets) + "| fits to first adequate model")
        for tag, method in methods:
            rr = [r for r in runs if r["network"] == net and r["method"] == method and r["tag"] == tag]
            line = f"{tag + '/' + method:20s}{len(rr):3d}  "
            for b in budgets:
                models = [reported(r["steps"], b) for r in rr]
                adq = [m for m in models if m and m.get("adequate")]
                qs = [m["q"] for m in models if m]
                bics = [m["bic"] for m in adq if m.get("bic") is not None]
                mq = med(qs + [float("inf")] * (len(rr) - len(qs))) if rr else None
                line += f"|      {len(adq)}/{len(rr)} {fmt(med(bics), 1):>7s} {fmt(mq):>6s} "
                rows.append({"network": net, "tag": tag, "method": method, "budget": b, "reps": len(rr),
                             "n_adequate": len(adq), "median_bic_adequate": med(bics), "median_q": mq,
                             "terms": [m["terms"] if m else None for m in models]})
            hits = [next((s["fit"] for s in r["steps"] if s.get("best_adequate")), None) for r in rr]
            reached = [h for h in hits if h is not None]
            line += f"| {len(reached)}/{len(rr)} reached; median fits {fmt(med(reached), 0)}"
            print(line)
    if args.out:
        (fe.EXP / "analysis" / args.out).write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main()
