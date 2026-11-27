#!/usr/bin/env python3
"""Consistency check for PROTOCOL 2b item 8.

The three networks evaluated on 2026-11-12 (analysis/diag_long_s{1,2}.jsonl, before the density-runaway guard
and the 12 h limit existed) were evaluated again under S_eval-L (analysis/reeval_long_s{1,2}.jsonl).  A model
that does not trigger the guard must come out numerically identical.  Prints what agrees and what differs.
"""
import json, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1] / "analysis"
jl = lambda p: {(r["network"], r["spec_hash"]): r for r in map(json.loads, open(p))} if p.exists() else {}
tot = same = 0
diff = []
for lab in ("s1", "s2"):
    old, new = jl(A / f"diag_long_{lab}.jsonl"), jl(A / f"reeval_long_{lab}.jsonl")
    for k, o in old.items():
        n = new.get(k)
        if n is None:
            continue
        tot += 1
        keys = ("status", "eligible", "adequate", "q", "max_abs_t", "bic", "density_abs_rel_error")
        if all(o.get(x) == n.get(x) for x in keys):
            same += 1
        else:
            diff.append((lab, k[0], k[1], {x: (o.get(x), n.get(x)) for x in keys if o.get(x) != n.get(x)},
                         round((o.get("runtime_seconds") or 0) / 3600, 2), round((n.get("runtime_seconds") or 0) / 3600, 2)))
    missing_old = [k for k in new if k[0] in ("uk_faculty", "faux_dixon", "faux_magnolia") and k not in old]
    print(f"{lab}: old rows {len(old)}, new rows on the three networks "
          f"{sum(k[0] in ('uk_faculty', 'faux_dixon', 'faux_magnolia') for k in new)}, new without an old row {len(missing_old)}")
print(f"compared {tot}: identical {same}, different {len(diff)}")
for d in diff:
    print("  DIFF", d)
