#!/usr/bin/env python3
"""Why was each Stage I candidate of a method unusable?  Diagnostic only; nothing is changed.

  diagnose_stage1.py RUNS_TAG METHOD NETWORK [NETWORK ...]
"""
import glob, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe

def short(t):
    f = t.split("(")[0]
    if "decay" in t: f += t.split("decay=")[1].split(",")[0]
    if '"' in t: f += ":" + t.split('"')[1]
    return f

tag, method, nets = sys.argv[1], sys.argv[2], sys.argv[3:]
root = fe.EXP / "runs" / fe.CONFIG["protocol_id"] / tag
for net in nets:
    ctx = fe.context(net); b = ctx["basic"]
    print(f"===== {net}: {b['nodes']} nodes, {b['edges']} edges, density {b['density']:.3f}, directed={b['directed']}; "
          f"library {len(ctx['admissible_terms'])} terms; node attributes: {ctx['attributes']['usable_node_covariates'] or 'none'}")
    for p in sorted(glob.glob(str(root / net / method / "rep*" / "trajectory.jsonl"))):
        P = Path(p); rep = P.parent.name
        summary = json.loads((P.parent / "summary.json").read_text())
        call = json.loads((P.parent / "llm_calls" / "001_stage1.json").read_text())
        proposed = (call.get("parsed") or {}).get("specifications") or []
        print(f"  {rep}: the LLM proposed {len(proposed)} specifications; "
              f"dropped before fitting (incompatible/duplicate): {[n for n in summary['notes'] if n.startswith('stage1')] or 'none'}; "
              f"fell back to edges-only: {any('fell back' in n for n in summary['notes'])}")
        for line in P.open():
            st = json.loads(line)
            if not st["origin"].startswith("llm_candidate"):
                continue
            res, proc = fe.load_cell(net, st["terms"])
            fit = (res or {}).get("fit") or {}; den = (res or {}).get("density") or {}
            ts = [None if r.get("max_abs_t") is None else round(r["max_abs_t"], 2) for r in fit.get("sa_runs", [])]
            status = st["status"]
            if status == "DENSITY_REJECT":
                why = f"density check: simulated edge count {100 * (den.get('relative_error') or 0):+.0f}% vs observed (limit ±25%); SA |t| per attempt {ts}"
            elif status == "NOT_CONVERGED":
                why = f"not converged: SA |t| over {len(ts)} attempts {ts} (limit 0.3); density error {100 * (den.get('abs_relative_error') or 0):.0f}%"
            elif status == "TIMEOUT":
                why = f"wall-clock limit; stage reached: {(res or {}).get('stage')}; SA |t| {ts}"
            elif status == "FIT_FAIL":
                why = f"estimation failed: {str((res or {}).get('error'))[:100]}"
            elif status == "OK":
                why = f"eligible; adequate={st.get('adequate')}; max|z|={st['q']:.1f}; GOF p={st.get('gof_p')}"
            else:
                why = status
            secs = round((proc or {}).get("runtime_seconds") or 0)
            print(f"      candidate {st['origin'][-1]} [{status}] {' + '.join(short(t) for t in st['terms'][1:])}")
            print(f"          {why}  ({secs}s)")
