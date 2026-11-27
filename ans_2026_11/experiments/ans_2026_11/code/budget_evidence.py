#!/usr/bin/env python3
"""Evidence for the efficiency argument (PROTOCOL change log 2026-11-16 18:25, post hoc, CPU only).

  budget_evidence.py            writes analysis/budget_evidence.md and analysis/figures/anytime_{synthetic,real}.{pdf,png}

1. Real networks: Forge with 12 fits against each baseline with 12, 25 and 50 fits under S_eval-L (adequate reported
   models; mean rank under the 6c order), test networks first, development networks apart.
2. Anytime curves: synthetic test set (exact recovery against the number of fits) and real networks (share of runs
   whose reported model is adequate under S_eval-L against the number of fits).  Forge to 12 fits, baselines to 50.
3. Time and cost: seconds per fit by method and network, LLM calls / waiting time / cost per Forge run, time per run.

Sections whose S_eval-L rows are not complete yet say so and count the missing models as "not evaluated".
"""
import collections, csv, glob, json, os, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported

METHODS = [R.FORGE] + R.BASELINES
NAMES = R.NAMES
FIG = fe.EXP / "analysis" / "figures"
B_FORGE, B_MAX = 12, 50
SMALL = R.DEV + R.TEST


# ---------------------------------------------------------------- helpers
def runs_with_dirs(net, method):
    out = []
    for root in R.roots(net):
        for p in sorted(glob.glob(str(root / net / method / "rep*" / "trajectory.jsonl"))):
            if os.path.exists(p.replace("trajectory.jsonl", "summary.json")):
                out.append((Path(p).parent, [json.loads(l) for l in open(p)]))
    return out


def verdict(long, net, steps, b):
    """'adequate', 'usable', 'unusable', 'none' (no reported model) or 'missing' (not evaluated under both seed blocks)."""
    x = reported(steps, b)
    if x is None:
        return "none"
    pair = long.long.get((net, x["spec_hash"]), {})
    if pair.get("s1") is None or pair.get("s2") is None:
        return "missing"
    v = long.view(net, x)
    return "adequate" if v["eligible"] and v["adequate"] else "usable" if v["eligible"] else "unusable"


def key(long, net, steps, b):
    """Sort key of the 6c order (smaller is better), as Report.key."""
    return long.key(net, steps, b)


def mean_ranks(long, net, budgets):
    """budgets: method -> b.  The runs of all methods ranked together; method -> mean rank."""
    from scipy.stats import rankdata
    keys = [(m, key(long, net, s, b)) for m, b in budgets.items() for s in R.load_runs(net, m)]
    pos = {k: i for i, k in enumerate(sorted({k for _, k in keys}))}
    r = rankdata([pos[k] for _, k in keys], method="average")
    out = collections.defaultdict(list)
    for (m, _), x in zip(keys, r):
        out[m].append(float(x))
    return {m: st.mean(v) for m, v in out.items()}


# ---------------------------------------------------------------- 1. table
def table_real(long):
    out = ["## 1. Real networks: Forge with 12 fits against the baselines with 12, 25 and 50 fits (S_eval-L)", "",
           "Reported model of each run at b fits (6c order: adequate by BIC, then usable by max|z|), evaluated under S_eval-L "
           "(usable / adequate only if so under both seed blocks). A run that stopped before b fits keeps the model it had "
           "when it stopped (stepwise stops by its own rule; hill-climb and random local search stop when no untried edit is left). "
           "Five repetitions per method and network. The five large networks are not included: there the baselines "
           "(random and TPE only) have 7 fits and no longer runs exist.", ""]
    missing = set()
    for name, nets in (("Test networks (10)", R.TEST), ("Development networks (4; used for tuning, shown apart)", R.DEV)):
        out += [f"### {name}", "", "**Adequate reported models** (of 5 per network)", "",
                "| network | Forge, 12 fits | " + " | ".join(f"{NAMES[m]}, {b}" for m in R.BASELINES for b in (12, 25, 50)) + " |",
                "|---|---|" + "---|" * (3 * len(R.BASELINES))]
        tot = collections.Counter()
        n_runs = collections.Counter()
        for net in nets:
            cells = []
            for m, b in [(R.FORGE, B_FORGE)] + [(m, b) for m in R.BASELINES for b in (12, 25, 50)]:
                vs = [verdict(long, net, s, b) for s in R.load_runs(net, m)]
                missing |= {(net, reported(s, b)["spec_hash"]) for s, v in zip(R.load_runs(net, m), vs) if v == "missing"}
                tot[(m, b)] += vs.count("adequate")
                n_runs[(m, b)] += len(vs)
                cells.append(f"{vs.count('adequate')}/{len(vs)}" + (f" ({vs.count('missing')} not evaluated)" if "missing" in vs else ""))
            out.append(f"| {net} | " + " | ".join(cells) + " |")
        out.append("| **total** | " + " | ".join(f"**{tot[k]}/{n_runs[k]}**" for k in
                                                   [(R.FORGE, B_FORGE)] + [(m, b) for m in R.BASELINES for b in (12, 25, 50)]) + " |")
        out += ["", "**Mean rank under the 6c order** (Forge at 12 fits and the five baselines at b' fits, 30 runs ranked together "
                "per network, 1 = best; last row: mean over the networks, and on how many networks Forge has the better / equal / worse mean rank)", "",
                "| network | b' | Forge, 12 fits | " + " | ".join(NAMES[m] for m in R.BASELINES) + " |", "|---|---|---|" + "---|" * len(R.BASELINES)]
        summary = {}
        for bp in (12, 25, 50):
            acc = collections.defaultdict(list)
            for net in nets:
                r = mean_ranks(long, net, {R.FORGE: B_FORGE, **{m: bp for m in R.BASELINES}})
                for m in METHODS:
                    acc[m].append(r[m])
                out.append(f"| {net} | {bp} | {r[R.FORGE]:.1f} | " + " | ".join(f"{r[m]:.1f}" for m in R.BASELINES) + " |")
            summary[bp] = acc
        for bp, acc in summary.items():
            cells = []
            for m in R.BASELINES:
                w = sum(f < x for f, x in zip(acc[R.FORGE], acc[m]))
                e = sum(f == x for f, x in zip(acc[R.FORGE], acc[m]))
                cells.append(f"**{st.mean(acc[m]):.1f}** ({w} / {e} / {len(nets) - w - e})")
            out.append(f"| **mean over networks** | **{bp}** | **{st.mean(acc[R.FORGE]):.1f}** | " + " | ".join(cells) + " |")
        out.append("")
    return out, missing


# ---------------------------------------------------------------- 2. curves
def real_curves(long, nets):
    """method -> list over b = 1..bmax of (adequate, usable, runs, missing)."""
    out = {}
    for m in METHODS:
        bmax = B_FORGE if m == R.FORGE else B_MAX
        rows = []
        for b in range(1, bmax + 1):
            vs = [verdict(long, net, s, b) for net in nets for s in R.load_runs(net, m)]
            rows.append((vs.count("adequate"), vs.count("adequate") + vs.count("usable"), len(vs), vs.count("missing")))
        out[m] = rows
    return out


def synthetic_curves():
    """Exact recovery against the number of fits on the 60 synthetic test networks (Forge: tag syntest, 12 fits;
    baselines: tag syntest50, 50 fits)."""
    argv, sys.argv = sys.argv, sys.argv[:1]
    import recovery_budget as rb
    sys.argv = argv
    curves, n = {}, None
    for m in METHODS:
        runs = rb.load("syntest" if m == R.FORGE else "syntest50", m)
        n = len(runs)
        curves[m] = [sum(rb.exact(net, steps, b) for net, steps in runs.items()) for b in range(1, (B_FORGE if m == R.FORGE else B_MAX) + 1)]
    return {"curves": curves, "n": n}


STYLE = {"forge3": ("#1b6ca8", "-", 2.6), "stepwise": ("#d1495b", "-", 1.6), "hill_null": ("#edae49", "-", 1.6),
         "rand_rand": ("#66a182", "--", 1.4), "random": ("#8d99ae", ":", 1.6), "tpe": ("#7b2cbf", "--", 1.4)}


def plot(curves, ylabel, title, path, denom=None, as_share=False, note=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6.2, 3.9))
    for m, ys in curves.items():
        c, ls, lw = STYLE[m]
        xs = range(1, len(ys) + 1)
        ax.plot(xs, ys, color=c, ls=ls, lw=lw, label=NAMES[m] + (f" (to {len(ys)} fits)" if m == R.FORGE else ""), zorder=3 if m == R.FORGE else 2)
        if m == R.FORGE:
            ax.plot([len(ys)], [ys[-1]], "o", color=c, ms=5, zorder=4)
            ax.axhline(ys[-1], color=c, lw=0.8, ls=(0, (1, 3)), zorder=1)
            ax.annotate("Forge at 12 fits (reference line, not data)", (len(ys) + 1.2, ys[-1]), xytext=(0, 3),
                        textcoords="offset points", color=c, fontsize=7, ha="left", va="bottom")
    ax.set_xlabel("number of fits")
    ax.set_ylabel(ylabel)
    ax.set_xlim(1, B_MAX)
    ax.set_ylim(0, 1.0 if as_share else denom)
    ax.set_xticks([1, 7, 12, 25, 50])
    ax.grid(alpha=0.25, lw=0.5)
    ax.set_title(title, fontsize=10)
    ax.legend(fontsize=7.5, frameon=False, loc="lower right" if not note else "upper left", ncol=2)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    FIG.mkdir(exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(str(path) + "." + ext, dpi=200)
    plt.close(fig)


def first_reach(ys, target):
    return next((i + 1 for i, y in enumerate(ys) if y >= target), None)


def section_curves(long):
    out = ["## 2. Anytime curves", ""]
    # synthetic
    syn = synthetic_curves()
    plot(syn["curves"], f"networks recovered exactly (of {syn['n']})", "Synthetic test set (120 nodes, neutral description)",
         FIG / "anytime_synthetic", denom=syn["n"])
    out += ["### Synthetic test set (120 nodes, neu description, 60 networks)", "", "![anytime, synthetic](figures/anytime_synthetic.png)", "",
            "Number of networks whose reported model has exactly the mechanisms of the generating model, against the number of fits "
            "(search-time reported model). Forge has 12 fits; the baselines 50 (`syntest50`).", "",
            "| fits | " + " | ".join(NAMES[m] for m in METHODS) + " |", "|---|" + "---|" * len(METHODS)]
    for b in (1, 2, 3, 5, 7, 10, 12, 15, 20, 25, 30, 40, 50):
        out.append(f"| {b} | " + " | ".join(str(syn["curves"][m][b - 1]) if b <= len(syn["curves"][m]) else "–" for m in METHODS) + " |")
    f7, f12 = syn["curves"][R.FORGE][6], syn["curves"][R.FORGE][11]
    out += ["", f"Fits a baseline needs to reach Forge's count (Forge: {f7} at 7 fits, {f12} at 12 fits):", "",
            "| baseline | to reach Forge at 7 fits | to reach Forge at 12 fits | count at 50 fits |", "|---|---|---|---|"]
    for m in R.BASELINES:
        ys = syn["curves"][m]
        g = lambda t: (lambda k: f"{k} fits ({k / (7 if t == f7 else 12):.1f}x)" if k else "not within 50 fits")(first_reach(ys, t))
        out.append(f"| {NAMES[m]} | {g(f7)} | {g(f12)} | {ys[-1]}/{syn['n']} |")
    out.append("")
    # real
    for label, nets, stem in (("Test networks (10 networks, 50 runs per method)", R.TEST, "anytime_real"),
                              ("Development networks (4 networks, 20 runs per method; used for tuning)", R.DEV, "anytime_real_dev")):
        cur = real_curves(long, nets)
        miss = sum(r[3] for rows in cur.values() for r in rows)
        share = {m: [r[0] / r[2] for r in rows] for m, rows in cur.items()}
        plot(share, "share of runs with an adequate reported model", label.split(" (")[0] + ", S_eval-L", FIG / stem, as_share=True)
        n = cur[R.FORGE][0][2]
        out += [f"### {label}", "", f"![anytime, real]({'figures/' + stem + '.png'})", "",
                "Runs whose reported model at b fits is adequate under S_eval-L (both seed blocks). "
                + (f"**{miss} run-by-b cells are not evaluated yet and count as not adequate.**" if miss else "Every model is evaluated."), "",
                "| fits | " + " | ".join(NAMES[m] for m in METHODS) + " |", "|---|" + "---|" * len(METHODS)]
        for b in (1, 2, 3, 5, 7, 10, 12, 15, 20, 25, 30, 40, 50):
            out.append(f"| {b} | " + " | ".join(f"{cur[m][b - 1][0]}/{cur[m][b - 1][2]}" if b <= len(cur[m]) else "–" for m in METHODS) + " |")
        f7, f12 = cur[R.FORGE][6][0], cur[R.FORGE][11][0]
        out += ["", f"Fits a baseline needs to reach Forge's number of adequate runs (Forge: {f7}/{n} at 7 fits, {f12}/{n} at 12 fits):", "",
                "| baseline | to reach Forge at 7 fits | to reach Forge at 12 fits | adequate at 50 fits | usable at 50 fits |", "|---|---|---|---|---|"]
        for m in R.BASELINES:
            ys = [r[0] for r in cur[m]]
            g = lambda t, b0: (lambda k: f"{k} fits ({k / b0:.1f}x)" if k else "not within 50 fits")(first_reach(ys, t))
            out.append(f"| {NAMES[m]} | {g(f7, 7)} | {g(f12, 12)} | {ys[-1]}/{n} | {cur[m][-1][1]}/{n} |")
        out += ["", f"Forge: usable {cur[R.FORGE][6][1]}/{n} at 7 fits, {cur[R.FORGE][11][1]}/{n} at 12 fits.", ""]
    return out


# ---------------------------------------------------------------- 3. time and cost
def section_time(long):
    out = ["## 3. Time and cost", "",
           "From the existing search records. Seconds per fit = the estimation time recorded for each model fitted during search "
           "(SA estimation, density check and GOF simulation; a fit served from the cache counts with the time of its original "
           "estimation). One fit runs on one core. Searches on the four development networks ran on the laptop, all others on "
           "CARC, so times are comparable between methods on one network but not between those two groups of networks. "
           "A fit that hits the time limit counts with the limit.", "",
           "### Mean seconds per fit, by method and network", "",
           "| network | where | " + " | ".join(f"{NAMES[m]}" for m in METHODS) + " | " + f"{NAMES['llm_rand']} |",
           "|---|---|" + "---|" * (len(METHODS) + 1)]
    per_fit = collections.defaultdict(list)
    for net in R.DEV + R.TEST + R.LARGE:
        cells = []
        for m in METHODS + ["llm_rand"]:
            secs = [x["eval_seconds"] for s in R.load_runs(net, m) for x in s if x.get("eval_seconds") is not None]
            if m in METHODS:
                per_fit[m] += secs
            cells.append(f"{st.mean(secs):.0f} (n = {len(secs)})" if secs else "not run")
        out.append(f"| {net} | {'laptop' if net in R.DEV else 'CARC'} | " + " | ".join(cells) + " |")
    out.append("")

    out += ["### Forge: LLM calls, waiting time and cost per run", "",
            "Per run (mean over the repetitions): fits, LLM calls, seconds spent waiting for the LLM (sum over the calls), "
            "LLM cost as charged, seconds spent fitting, and the share of the run's time that is LLM waiting. "
            "Runs on the development networks glasgow_s50 and krackhardt had a budget of 15 fits; all others 12 (7 on the large networks).", "",
            "| network | runs | fits | LLM calls | LLM seconds | LLM cost (USD) | fit seconds | total seconds | LLM share of time |",
            "|---|---|---|---|---|---|---|---|---|"]
    tot = collections.defaultdict(list)
    forge_time = {}
    for net in R.DEV + R.TEST + R.LARGE:
        rows = []
        for d, steps in runs_with_dirs(net, R.FORGE):
            calls = [json.load(open(p)) for p in sorted(glob.glob(str(d / "llm_calls" / "*.json")))]
            summ = json.load(open(d / "summary.json"))
            rows.append({"fits": len(steps), "calls": len(calls), "llm_s": sum(c.get("seconds") or 0 for c in calls),
                         "cost": sum((c.get("usage") or {}).get("cost_usd") or 0 for c in calls),
                         "cost_summary": summ.get("llm_cost_usd") or 0,
                         "fit_s": sum(x.get("eval_seconds") or 0 for x in steps)})
        if not rows:
            continue
        mean = {k: st.mean(r[k] for r in rows) for k in rows[0]}
        forge_time[net] = mean
        group = "large" if net in R.LARGE else "dev" if net in R.DEV else "test"
        for r in rows:
            tot[group].append(r)
        total = mean["llm_s"] + mean["fit_s"]
        out.append(f"| {net} | {len(rows)} | {mean['fits']:.1f} | {mean['calls']:.1f} | {mean['llm_s']:.0f} | {mean['cost']:.3f} | "
                   f"{mean['fit_s']:.0f} | {total:.0f} | {100 * mean['llm_s'] / total:.0f}% |")
    for group, name in (("test", "10 test networks"), ("dev", "4 development networks"), ("large", "5 large networks")):
        rows = tot[group]
        m = {k: st.mean(r[k] for r in rows) for k in rows[0]}
        total = m["llm_s"] + m["fit_s"]
        out.append(f"| **{name}, mean per run** | {len(rows)} | {m['fits']:.1f} | {m['calls']:.1f} | {m['llm_s']:.0f} | {m['cost']:.3f} | "
                   f"{m['fit_s']:.0f} | {total:.0f} | {100 * m['llm_s'] / total:.0f}% |")
    allrows = [r for g in tot.values() for r in g]
    out += ["", f"All {len(allrows)} Forge runs on real networks: LLM cost {sum(r['cost'] for r in allrows):.2f} USD in total "
            f"(sum of the per-call charges; the run summaries give {sum(r['cost_summary'] for r in allrows):.2f}), "
            f"median {st.median(r['cost'] for r in allrows):.3f}, maximum {max(r['cost'] for r in allrows):.3f} USD per run; "
            f"{st.mean(r['calls'] for r in allrows):.1f} LLM calls per run on average.", ""]

    out += ["### Time per run: Forge with 12 fits against a baseline with 12, 25 and 50 fits (small networks)", "",
            "Mean seconds per run: Forge = fitting + LLM waiting, whole run; baseline = fitting time of its first b fits "
            "(a baseline has no LLM time; the time of its own proposal step is negligible). "
            "In brackets: baseline time divided by Forge's time on that network.", "",
            "| network | Forge (fit + LLM) | " + " | ".join(f"{NAMES[m]}, {b}" for m in ("stepwise", "hill_null", "tpe") for b in (12, 25, 50)) + " |",
            "|---|---|" + "---|" * 9]
    ratios = collections.defaultdict(list)
    for net in SMALL:
        f = forge_time[net]["llm_s"] + forge_time[net]["fit_s"]
        cells = []
        for m in ("stepwise", "hill_null", "tpe"):
            for b in (12, 25, 50):
                t = st.mean(sum(x.get("eval_seconds") or 0 for x in s[:b]) for s in R.load_runs(net, m))
                ratios[(m, b)].append(t / f)
                cells.append(f"{t:.0f} ({t / f:.1f}x)")
        out.append(f"| {net} | {f:.0f} | " + " | ".join(cells) + " |")
    out.append("| **median ratio over the 14 networks** | 1 | " + " | ".join(f"**{st.median(ratios[(m, b)]):.1f}x**" for m in ("stepwise", "hill_null", "tpe") for b in (12, 25, 50)) + " |")
    out.append("")
    out += synthetic_time()
    return out


def synthetic_time():
    """Time per run on the synthetic test set (all on CARC): Forge with 12 fits (fit + LLM) against the baselines."""
    argv, sys.argv = sys.argv, sys.argv[:1]
    import recovery_budget as rb
    sys.argv = argv
    forge = []
    for p in sorted(glob.glob(str(rb.ROOT / "syntest" / "syn3_test_*" / R.FORGE / "rep1" / "trajectory.jsonl"))):
        d = Path(p).parent
        if d.parts[-3] not in rb.TRUTH or not (d / "summary.json").exists():
            continue
        steps = [json.loads(l) for l in open(p)]
        calls = [json.load(open(q)) for q in glob.glob(str(d / "llm_calls" / "*.json"))]
        forge.append({"fit_s": sum(x.get("eval_seconds") or 0 for x in steps), "llm_s": sum(c.get("seconds") or 0 for c in calls),
                      "calls": len(calls), "cost": sum((c.get("usage") or {}).get("cost_usd") or 0 for c in calls), "fits": len(steps)})
    m = {k: st.mean(r[k] for r in forge) for k in forge[0]}
    total = m["fit_s"] + m["llm_s"]
    out = ["### Synthetic test set (120 nodes, neu, 60 networks; all on CARC): time per run", "",
           f"Forge, mean per run: {m['fits']:.1f} fits, {m['fit_s']:.0f} s fitting ({m['fit_s'] / m['fits']:.1f} s per fit), {m['calls']:.1f} LLM calls, "
           f"{m['llm_s']:.0f} s waiting for the LLM, {total:.0f} s in total ({100 * m['llm_s'] / total:.0f}% LLM), LLM cost {m['cost']:.3f} USD "
           f"({sum(r['cost'] for r in forge):.2f} USD for the {len(forge)} runs).", "",
           "| baseline | seconds per fit | time for 12 fits | 25 fits | 50 fits | fits to reach Forge's exact recovery at 12 fits | time for that many fits | relative to Forge's run |",
           "|---|---|---|---|---|---|---|---|"]
    syn = synthetic_curves()
    target = syn["curves"][R.FORGE][B_FORGE - 1]
    for b_m in R.BASELINES:
        runs = rb.load("syntest50", b_m)
        secs = [x.get("eval_seconds") or 0 for s in runs.values() for x in s]
        t = lambda b: st.mean(sum(x.get("eval_seconds") or 0 for x in s[:b]) for s in runs.values())
        k = first_reach(syn["curves"][b_m], target)
        out.append(f"| {NAMES[b_m]} | {st.mean(secs):.1f} | {t(12):.0f} s | {t(25):.0f} s | {t(50):.0f} s | "
                   + (f"{k} | {t(k):.0f} s | {t(k) / total:.2f}x |" if k else "not within 50 fits | – | – |"))
    out.append("")
    return out


def section_forge_gain(long):
    """What Forge's fits after the first one add on the real networks (added 2026-11-16 21:25, not in the 18:25 specification)."""
    out = ["### What Forge's fits 2 to 12 add on the real networks", "",
           "Added after the curves were seen (2026-11-16 21:25; not in the 18:25 specification). For every Forge run: the S_eval-L verdict "
           "of the reported model after 1 fit (the first Stage I candidate; \"none\" = that fit failed, so no model could be reported) "
           "and after 12 fits, and, where both are adequate and the model changed, the change in search-time BIC.", "",
           "| networks | runs | adequate after 1 fit | adequate after 12 | not adequate after 1 → adequate after 12 | adequate after 1 → not adequate after 12 | "
           "no usable model after 1 → usable, not adequate after 12 | adequate at both and model changed | of these, BIC lower at 12 | median BIC change |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for label, nets in (("test (10)", R.TEST), ("development (4)", R.DEV)):
        c = collections.Counter()
        d = []
        for net in nets:
            for s in R.load_runs(net, R.FORGE):
                v1, v12 = verdict(long, net, s, 1), verdict(long, net, s, 12)
                c["n"] += 1
                c["a1"] += v1 == "adequate"
                c["a12"] += v12 == "adequate"
                c["gain"] += v1 != "adequate" and v12 == "adequate"
                c["loss"] += v1 == "adequate" and v12 != "adequate"
                c["rescued"] += v1 in ("none", "unusable") and v12 == "usable"
                a, b = reported(s, 1), reported(s, 12)
                if v1 == v12 == "adequate" and a["spec_hash"] != b["spec_hash"]:
                    d.append(b["bic"] - a["bic"])
        out.append(f"| {label} | {c['n']} | {c['a1']} | {c['a12']} | {c['gain']} | {c['loss']} | {c['rescued']} | {len(d)} | "
                   f"{sum(x < 0 for x in d)} | {st.median(d):.1f} |" if d else f"| {label} | {c['n']} | {c['a1']} | {c['a12']} | {c['gain']} | {c['loss']} | {c['rescued']} | 0 | – | – |")
    out.append("")
    return out


def main():
    long = R.Report("long")
    head = ["# Evidence for the efficiency argument: budgets, anytime curves, time and cost", "",
            "Post hoc (PROTOCOL change log 2026-11-16 18:25). CPU only; no LLM call was made for this file.", ""]
    t1, missing = table_real(long)
    if missing:
        head += [f"**WARNING: {len(missing)} reported models at b = 12, 25 or 50 are not yet evaluated under S_eval-L (both seed blocks); "
                 "they count as not adequate and rank last in section 1.**", ""]
    text = "\n".join(head + t1 + section_curves(long) + section_forge_gain(long) + section_time(long)) + "\n"
    (fe.EXP / "analysis" / "budget_evidence.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
