#!/usr/bin/env python3
"""Calibration of MCMC settings on the large networks (not part of any comparison).

  calib_large.py TASK_INDEX     # 0..14 = 5 networks x 3 settings
Each task evaluates the WSDM final specification of one network under one setting
and prints fit time, SA t-ratios per restart, density error and q.
"""
import json, os, sys

SPECS = {
    "caltech_36": 'edges + gwesp(decay=0.5, fixed=TRUE) + gwdegree(decay=0.5, fixed=TRUE) + nodematch("house", levels=-1) + nodematch("year", levels=-1) + nodematch("status") + nodematch("highschool", levels=-1)',
    "email_eu_core": 'edges + mutual + gwesp(decay=0.5, fixed=TRUE) + nodematch("department") + gwdsp(decay=0.5, fixed=TRUE)',
    "college_msg": 'edges + mutual + gwesp(decay=0.5, fixed=TRUE) + gwidegree(decay=0.5, fixed=TRUE) + gwodegree(decay=0.5, fixed=TRUE) + nodeicov("days_active")',
    "bitcoin_alpha": 'edges + mutual + gwidegree(decay=0.5, fixed=TRUE) + gwodegree(decay=0.5, fixed=TRUE)',
    "twitch_ru": 'edges + gwdegree(decay=0.5, fixed=TRUE) + gwesp(decay=0.5, fixed=TRUE) + nodefactor("partner") + nodecov("views") + gwdsp(decay=0.5, fixed=TRUE)',
}
SETTINGS = {
    "calA": {"sa": {"interval": 1024, "burnin": 16384}, "gof": {"interval": 1000, "burnin": 100000}, "density": {"interval": 1000, "burnin": 100000}},
    "calB": {"sa": {"interval": 16384, "burnin": 262144}, "gof": {"interval": 20000, "burnin": 2000000}, "density": {"interval": 20000, "burnin": 2000000}},
    "calC": {"sa": {"interval": 131072, "burnin": 2097152}, "gof": {"interval": 100000, "burnin": 10000000}, "density": {"interval": 100000, "burnin": 10000000}},
}
task = int(sys.argv[1])
network = list(SPECS)[task // 3]
name = list(SETTINGS)[task % 3]
os.environ["FORGE_CONFIG_OVERRIDE"] = json.dumps({
    "protocol_id": name, "timeout_seconds": {"large": 6 * 3600}, "class_overrides": {"large": SETTINGS[name]}})
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import forge_eval as fe  # noqa: E402

terms = [t.strip() for t in SPECS[network].split(" + ")]
out = fe.evaluate(network, terms)
result, process = fe.load_cell(network, terms)
runs = [(r["run"], round(r["seconds"]), r.get("max_abs_t")) for r in ((result or {}).get("fit") or {}).get("sa_runs", [])]
print(json.dumps({"network": network, "setting": name, "status": out["status"], "q": out.get("q"),
                  "converged": out.get("converged"), "sa_runs": runs, "timing": (result or {}).get("timing"),
                  "density": out.get("density_abs_rel_error"), "stage": (result or {}).get("stage")}))
