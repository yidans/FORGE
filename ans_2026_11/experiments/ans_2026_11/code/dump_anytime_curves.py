#!/usr/bin/env python3
"""Write the numbers behind the anytime curves of budget_evidence.md to a file, so the figures can be redrawn.

  python3 code/dump_anytime_curves.py      -> analysis/figures/anytime_curves.json

Nothing is recomputed differently: the two functions of budget_evidence.py that produce the published curves
(synthetic_curves, real_curves) are called unchanged, for the same ten test networks (report.TEST).  The script
asserts the values quoted in budget_evidence.md (Forge 47/60 at 12 fits, forward selection first at or above 47 at 31 fits; 19/50 and 21/50 adequate at 1 and 12 fits).
Existing records only; no fit, no LLM call.  Written 2026-11-18 for the paper figures.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
import budget_evidence as B

syn = B.synthetic_curves()
real = B.real_curves(R.Report("long"), R.TEST)
assert syn["n"] == 60 and syn["curves"][R.FORGE][11] == 47 and syn["curves"]["stepwise"][29] < 47 <= syn["curves"]["stepwise"][30]
assert real[R.FORGE][0][0] == 19 and real[R.FORGE][11][0] == 21 and real[R.FORGE][0][2] == 50
assert all(r[3] == 0 for rows in real.values() for r in rows)
out = {"note": "index 0 = 1 fit. synthetic: networks (of n) recovered exactly. real: adequate reported models, of runs, on the ten test networks of report.TEST under S_eval-L.",
       "names": {m: R.NAMES[m] for m in syn["curves"]},
       "synthetic": {"n": syn["n"], "exact": syn["curves"]},
       "real": {"networks": R.TEST, "runs": real[R.FORGE][0][2], "adequate": {m: [r[0] for r in rows] for m, rows in real.items()},
                "usable": {m: [r[1] for r in rows] for m, rows in real.items()}}}
(fe.EXP / "analysis" / "figures" / "anytime_curves.json").write_text(json.dumps(out, indent=1))
print({m: (v[6], v[11]) for m, v in out["real"]["adequate"].items()})
