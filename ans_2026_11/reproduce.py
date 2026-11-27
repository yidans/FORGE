"""Export the paper's recorded results without fitting models or calling an LLM.

Usage: python reproduce.py --output derived
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

from scipy.stats import rankdata

ROOT = Path(__file__).resolve().parent
EXP = ROOT / "experiments/ans_2026_11"
sys.path.insert(0, str(EXP / "code"))
import report as R
from analyze import reported
from recovery import mech


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "derived")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    batch2 = json.loads((EXP / "data/batch2_networks.json").read_text())["networks"]
    test = R.TEST + batch2
    roles = {n: "development" for n in R.DEV}
    roles.update({n: "test" for n in test})
    roles.update({n: "large" for n in R.LARGE})
    truth = {}
    for path in sorted((EXP / "data").glob("*truth*.csv")):
        with path.open() as handle:
            for row in csv.DictReader(handle):
                truth[row["network"]] = {**row, "truth_file": path.name}

    catalog = []
    for path in sorted((EXP / "data/contexts").glob("*.json")):
        ctx = json.loads(path.read_text())
        n = path.stem
        tr = truth.get(n, {})
        group = roles.get(n, "anonymized" if n.startswith("anon_") else "synthetic")
        catalog.append({"network_id": n, "analysis_group": group,
                        "actors": ctx["basic"]["nodes"], "ties": ctx["basic"]["edges"],
                        "directed": ctx["basic"]["directed"],
                        "term_library_size": len(ctx["admissible_terms"]),
                        "condition": tr.get("condition", ""), "replicate": tr.get("replicate", ""),
                        "truth_file": tr.get("truth_file", ""),
                        "main_120_actor_comparison": int(tr.get("nodes") == "120" and
                            tr.get("set") == "test" and int(tr.get("replicate", 100)) <= 6),
                        "context_file": str(path.relative_to(ROOT)),
                        "network_rds": f"experiments/ans_2026_11/data/networks/{n}.rds"})
    write_csv(args.output / "network_catalog.csv", catalog)

    report = R.Report("long")
    rows = []
    methods = [R.FORGE] + R.BASELINES
    for net in test:
        trajectories = [(m, i, steps) for m in methods
                        for i, steps in enumerate(R.load_runs(net, m), 1)]
        for budget in (7, 12):
            keys = [report.key(net, steps, budget) for _, _, steps in trajectories]
            distinct = {key: i for i, key in enumerate(sorted(set(keys)))}
            ranks = rankdata([distinct[key] for key in keys], method="average")
            for (method, repetition, steps), rank in zip(trajectories, ranks):
                model = reported(steps, budget)
                view = report.view(net, model) if model else None
                rows.append({"network_id": net, "method": method, "repetition": repetition,
                             "fit_budget": budget, "reported_model_id": model["spec_hash"] if model else "",
                             "terms": json.dumps(model["terms"]) if model else "[]",
                             "evaluation_available": int(view is not None),
                             "usable": int(bool(view and view["eligible"])),
                             "adequate": int(bool(view and view["adequate"])),
                             "q": view.get("q") if view else None,
                             "bic": view.get("bic") if view else None,
                             "rank_within_network": float(rank)})
    write_csv(args.output / "main_test_runs.csv", rows)
    totals = []
    for budget in (7, 12):
        for method in methods:
            sub = [r for r in rows if r["fit_budget"] == budget and r["method"] == method]
            totals.append({"method": method, "fit_budget": budget, "runs": len(sub),
                           "adequate_runs": sum(r["adequate"] for r in sub),
                           "usable_runs": sum(r["usable"] for r in sub)})
    write_csv(args.output / "main_test_totals.csv", totals)

    synthetic = []
    for net, tr in sorted(truth.items()):
        if tr.get("set") != "test" or tr.get("nodes") != "120" or int(tr["replicate"]) > 6:
            continue
        true = {mech(t.strip()) for t in tr["true_terms"].split("|")}
        true_attrs = {m.split(":")[1] for m in true if ":" in m}
        for path in sorted((EXP / "carc_results/syntest" / net).glob("*/rep1/trajectory.jsonl")):
            if not (path.parent / "summary.json").exists():
                continue
            steps = [json.loads(line) for line in path.read_text().splitlines()]
            for budget in (7, 12):
                model = reported(steps, budget)
                got = {mech(t) for t in model["terms"]} if model else set()
                synthetic.append({"network_id": net, "condition": tr["condition"],
                                  "generating_model": tr["setting"], "method": path.parts[-3],
                                  "fit_budget": budget, "model_available": int(model is not None),
                                  "exact_recovery": int(model is not None and got == true),
                                  "contains_unrelated_attribute": int(any(
                                      ":" in m and m.split(":")[1] not in true_attrs for m in got)),
                                  "true_effects": json.dumps(sorted(true)),
                                  "reported_effects": json.dumps(sorted(got)),
                                  "trajectory_file": str(path.relative_to(ROOT))})
    write_csv(args.output / "synthetic_test_runs.csv", synthetic)

    summary = {"network_files": len(catalog), "network_groups": dict(Counter(r["analysis_group"] for r in catalog)),
               "main_run_rows": len(rows), "missing_final_evaluations": len(report.missing_keys),
               "main_results_12_fits": [r for r in totals if r["fit_budget"] == 12],
               "neutral_exact_recovery_12_fits": dict(Counter(r["method"] for r in synthetic
                   if r["condition"] == "neu" and r["fit_budget"] == 12 and r["exact_recovery"]))}
    (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    label = f"both batches ({len(test)} test networks)"
    report.section_b(test, 12, label)
    (args.output / "main_comparison_recomputed.md").write_text("\n".join(report.lines) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
