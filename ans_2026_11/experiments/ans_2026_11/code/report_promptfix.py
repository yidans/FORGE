#!/usr/bin/env python3
"""Experiment B (PROTOCOL change log 2026-11-17 11:44; details fixed 2026-11-18 before this script touched the data):
frozen Forge with two prompt changes, five large networks, three runs each, 7 fits.  Run once, never tuned.

  report_promptfix.py [--out analysis/report_promptfix.md]

Nothing is refitted.  Two questions, both with the rule written down before the runs:
  (a) behaviour: does a run fit at least one main-effect term of a categorical attribute (nodefactor family)?
      Only Caltech and Twitch have such terms in their library.  Reference: the frozen Forge runs 1-3.
  (b) outcome: reported models at 7 fits under S_eval-L, ranked together with frozen Forge, random and TPE in the
      adequacy-then-BIC order (the `ranks` of report.py).  "Improved" only if the mean rank of the changed version is
      strictly better than that of frozen Forge on at least 3 of the 5 networks.
"""
from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe  # noqa: E402
import report as R  # noqa: E402
from analyze import reported  # noqa: E402

ROOT = fe.EXP / "carc_results"
PF = "forge3_pf"                    # column name used only inside this script; the runs are method forge3 under tag promptfix
B = 7
REPS = (1, 2, 3)
CAT_MAIN = ("nodefactor", "nodeifactor", "nodeofactor")
CAT_NETS = ["caltech_36", "twitch_ru"]          # the only large networks whose library has categorical main effects (11:44)
COLS = [PF, R.FORGE, "random", "tpe"]


def read(path):
    return [json.loads(line) for line in open(path)]


def run_dirs(tag, net):
    return [d for d in (ROOT / tag / net / R.FORGE / f"rep{k}" for k in REPS) if (d / "summary.json").exists()]


def family(term):
    return term.split("(")[0].strip()


def is_cat_main(term):
    return family(term) in CAT_MAIN


def is_attr(term):
    return '"' in term                      # every attribute term names its attribute in quotes


def behaviour(tag, net):
    rows = []
    for d in run_dirs(tag, net):
        steps = read(d / "trajectory.jsonl")[:B]
        cat = [s for s in steps if any(is_cat_main(t) for t in s["terms"])]
        attr = [s for s in steps if any(is_attr(t) for t in s["terms"])]
        rep_model = reported(steps, B)
        rows.append({"rep": d.name, "fits": len(steps), "cat_fits": len(cat), "attr_fits": len(attr),
                     "cat_terms": sorted({t for s in cat for t in s["terms"] if is_cat_main(t)}),
                     "cat_status": [s["status"] for s in cat],
                     "cat_reported": bool(rep_model) and any(is_cat_main(t) for t in rep_model["terms"])})
    return rows


def calls(tag, net):
    total = bad = 0
    cost = 0.0
    for d in run_dirs(tag, net):
        cost += json.load(open(d / "summary.json")).get("llm_cost_usd") or 0.0
        for p in glob.glob(str(d / "llm_calls" / "*.json")):
            total += 1
            bad += json.load(open(p)).get("parsed") is None
    return total, bad, cost


def loader(orig):
    def load(net, method):
        if method == PF:
            return [read(d / "trajectory.jsonl") for d in run_dirs("promptfix", net)]
        if method == R.FORGE:               # frozen Forge: the same three runs as in the main report
            return [read(d / "trajectory.jsonl") for d in run_dirs("main", net)]
        return orig(net, method)
    return load


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    lines = []
    say = lambda text="": lines.append(text)   # noqa: E731
    versions = [("changed prompts", "promptfix"), ("frozen Forge", "main")]

    say("# Prompt-change validation on the large networks (experiment B)")
    say()
    say("Decided on 2026-11-17 after the frozen Forge results on the large networks had been seen and diagnosed (PROTOCOL change log "
        "2026-11-17 09:15 and 11:44). Two changes only: Stage I is additionally given the mean degree of the nodes at each value of every "
        "categorical attribute, and one sentence of the Stage III prompt is replaced. Model (GPT-5.4), flow, budget (7 fits), seeds and "
        "evaluation are those of frozen Forge. Three runs per network. The runs were made once and the prompts were not adjusted afterwards. "
        "The diagnosis came from these same five networks, so this is not a test on new data, and the changed version is not a new version "
        "of Forge and does not enter the main table.")
    say()
    incomplete = [n for n in R.LARGE for _, tag in versions if len(run_dirs(tag, n)) != len(REPS)]
    if incomplete:
        say(f"WARNING: fewer than {len(REPS)} finished runs for: {', '.join(sorted(set(incomplete)))}.")
        say()

    # ------------------------------------------------------------------ (a) behaviour
    say("## (a) Behaviour: are main effects of categorical attributes fitted?")
    say()
    say("A fit counts if its specification contains a `nodefactor`-family term, whatever the outcome of the fit. Only Caltech and Twitch "
        "have such terms in their library.")
    say()
    say("| network | version | runs with at least one such fit | fits with such a term | fits with any attribute term | runs whose reported model has such a term | terms fitted (status of those fits during search) |")
    say("|---|---|---|---|---|---|---|")
    beh = {}
    for net in CAT_NETS:
        for name, tag in versions:
            rows = behaviour(tag, net)
            beh[(net, tag)] = rows
            fits = sum(r["fits"] for r in rows)
            detail = "; ".join(f"{r['rep']}: {', '.join(r['cat_terms'])} ({', '.join(r['cat_status'])})" for r in rows if r["cat_fits"]) or "–"
            say(f"| {net} | {name} | {sum(r['cat_fits'] > 0 for r in rows)}/{len(rows)} | {sum(r['cat_fits'] for r in rows)}/{fits} | "
                f"{sum(r['attr_fits'] for r in rows)}/{fits} | {sum(r['cat_reported'] for r in rows)}/{len(rows)} | {detail} |")
    say()
    say("Share of fits with any attribute term on the other three networks (no categorical main effect exists there):")
    say()
    say("| network | changed prompts | frozen Forge |")
    say("|---|---|---|")
    for net in [n for n in R.LARGE if n not in CAT_NETS]:
        cells = []
        for _, tag in versions:
            rows = behaviour(tag, net)
            cells.append(f"{sum(r['attr_fits'] for r in rows)}/{sum(r['fits'] for r in rows)}")
        say(f"| {net} | {cells[0]} | {cells[1]} |")
    say()
    ok = {net: sum(r["cat_fits"] > 0 for r in beh[(net, "promptfix")]) * 3 >= 2 * len(REPS) for net in CAT_NETS}

    # ------------------------------------------------------------------ (b) outcome
    say("## (b) Outcome: reported models at 7 fits under S_eval-L, adequacy-then-BIC order")
    say()
    say("Cell: runs whose reported model is adequate / runs · median BIC of those (or median max|z| of the usable reported models when none "
        "is adequate); mean rank in brackets (1 = best). All runs of the four columns are ranked together within a network.")
    say()
    orig_loader = R.load_runs
    R.NAMES[PF] = "Forge, changed prompts"
    better = equal = worse = 0
    try:
        R.load_runs = loader(orig_loader)
        rep = R.Report("long")
        say("| network | " + " | ".join(("frozen Forge" if m == R.FORGE else R.NAMES[m]) for m in COLS) + " | an adequate model exists | changed vs frozen |")
        say("|---|" + "---|" * (len(COLS) + 2))
        for net in R.LARGE:
            table, has_adequate = rep.ranks(net, B, COLS)
            d = table[R.FORGE] - table[PF]
            better, equal, worse = better + (d > 0), equal + (d == 0), worse + (d < 0)
            say(f"| {net} | " + " | ".join(rep.adequate_cell(net, m, B) + f" [{table[m]:.1f}]" for m in COLS)
                + f" | {'yes' if has_adequate else 'no'} | {'better' if d > 0 else ('equal' if d == 0 else 'worse')} |")
        say()
        say("Reported model of each run (terms; S_eval-L status under the two seed blocks):")
        say()
        say("| network | version | run | reported model | status s1 / s2 | adequate |")
        say("|---|---|---|---|---|---|")
        for net in R.LARGE:
            for name, m in (("changed prompts", PF), ("frozen Forge", R.FORGE)):
                for k, steps in enumerate(R.load_runs(net, m), 1):
                    model = reported(steps, B)
                    v = rep.view(net, model)
                    say(f"| {net} | {name} | {k} | {'`' + ' + '.join(model['terms']) + '`' if model else 'none (no usable fit)'} | "
                        f"{' / '.join(map(str, v['status'])) if v else '–'} | {'yes' if v and v['eligible'] and v['adequate'] else 'no'} |")
        say()
        missing = set(rep.missing_keys)
    finally:
        R.load_runs = orig_loader
        R.NAMES.pop(PF, None)

    say("## Calls and cost")
    say()
    say("| network | changed prompts: calls (unparseable), USD | frozen Forge: calls (unparseable), USD |")
    say("|---|---|---|")
    for net in R.LARGE:
        cells = ["{} ({}), {:.3f}".format(*calls(tag, net)) for _, tag in versions]
        say(f"| {net} | {cells[0]} | {cells[1]} |")
    say()

    say("## Statement required by the pre-specified rule")
    say()
    n_ok = sum(ok.values())
    word_a = {2: "supported", 1: "partly supported", 0: "not supported"}[n_ok]
    say("- (a) \"The blind spot comes from the prompt\": **" + word_a + "** (runs with a categorical main effect fitted, changed prompts: "
        + ", ".join(f"{net} {sum(r['cat_fits'] > 0 for r in beh[(net, 'promptfix')])}/{len(beh[(net, 'promptfix')])}" for net in CAT_NETS)
        + "; at least 2 of 3 required on both).")
    say(f"- (b) Mean rank of the changed version against frozen Forge over the five networks: better on {better}, equal on {equal}, "
        f"worse on {worse} (better on at least 3 required): **{'improved' if better >= 3 else 'not improved'}**.")
    say()
    if missing or incomplete:
        say("**No statement is made yet: runs or S_eval-L records are missing (see the warnings above"
            + (f"; {len(missing)} reported models without a complete S_eval-L record on {', '.join(sorted({n for n, _ in missing}))}" if missing else "") + ").**")
    elif better >= 3:
        say("**With the changed prompts the results on the large networks improve** (description: three runs per network, same five networks "
            "as the diagnosis); the behaviour finding is: " + word_a + ".")
    elif n_ok == 2:
        say("**The behaviour changed, the results did not improve.**")
    else:
        say(f"**The results did not improve; the explanation that the blind spot comes from the prompt is {word_a}.**")
    say()
    text = "\n".join(lines) + "\n"
    if a.out:
        (fe.EXP / a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
