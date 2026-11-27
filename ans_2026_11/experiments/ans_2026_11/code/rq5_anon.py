#!/usr/bin/env python3
"""RQ5 (PROTOCOL change log 2026-11-15): frozen Forge on anonymized copies of the five RQ4 networks.

The two comparisons fixed before the runs (description only, five networks):
  (a) mechanism overlap with the published / generating model (metrics and levels of rq4_overlap.py; level 1 primary)
      for anonymized Forge against original Forge and the five baselines, plus the first Stage I candidate;
  (b) number of adequate reported models under S_eval-L, and the 6c mean rank when anonymized Forge is ranked together
      with the six original methods.
Added on 2026-11-15 after the comparisons were fixed, labelled as a supplement in the output: (c) words in the LLM's
answers on the anonymized networks that would show it recognised the data set or guessed the setting.
Added on 2026-11-15 after the runs (post hoc): (d) the search-time seeds are derived from the network name, so the
anonymized runs used other seeds than the original runs; for every specification fitted under both, the two verdicts
are compared.  This shows how much of the difference at b = 7 and 12 can come from the seeds alone.

Inputs: carc_results/anonback (runs with the terms put back on the original names, written by anon_back.py),
carc_results/anon (the runs as they were made, with the logged LLM calls), analysis/reeval_long_s{1,2}_anon.jsonl.
Writes analysis/rq5_anonymized.md.

Second set (PROTOCOL change log 2026-11-16):  rq5_anon.py --variant anonseed
The same anonymized inputs, run with the search seeds of the original networks (run_search_seedalias.py), so that these
runs differ from the original Forge runs in the input only.  Same sections (a)-(c), each computed for this set together
with the six original methods exactly as for the first set; (d) becomes a check that a specification fitted on both
sides got the same search-time result; (e) puts the two anonymized sets side by side.  Inputs carc_results/anonseedback,
carc_results/anonseed, analysis/reeval_long_s{1,2}_anonseed.jsonl.  Writes analysis/rq5_anonymized_origseeds.md.
Both sets are kept; the file of the first set is not changed by the second.
"""
import argparse, collections, glob, json, os, re, statistics as st, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import report as R
from analyze import reported
from rq4_overlap import NETS, REF, level1, level2, mset, score, f

_ap = argparse.ArgumentParser()
_ap.add_argument("--variant", default="anon", choices=["anon", "anonseed"])
VARIANT = _ap.parse_args().variant
SEEDED = VARIANT == "anonseed"
ANON = "forge3_" + VARIANT
FIRST = "forge3_anon"                           # the first anonymized set, shown next to the second in section (e)
R.NAMES[ANON] = "Forge, anonymized input, seeds of the original network" if SEEDED else "Forge, anonymized input"
R.NAMES.setdefault(FIRST, "Forge, anonymized input")
MAP = {m["original"]: (anon, m) for anon, m in json.loads((fe.EXP / "data" / "anon_map.json").read_text()).items()}
_load = R.load_runs
ROOT = fe.EXP / "carc_results"                 # the test in the change log points this at a copy
OUT = fe.EXP / "analysis" / ("rq5_anonymized_origseeds.md" if SEEDED else "rq5_anonymized.md")


def load_runs(net, method):
    if method not in (ANON, FIRST):
        return _load(net, method)
    out = []
    for p in sorted(glob.glob(str(ROOT / (method[len("forge3_"):] + "back") / net / method / "rep*" / "trajectory.jsonl"))):
        if os.path.exists(p.replace("trajectory.jsonl", "summary.json")):
            out.append([json.loads(l) for l in open(p)])
    return out


R.load_runs = load_runs          # Report.ranks and Report.key now see the anonymized runs as a seventh method

# (c) words that would show recognition of the data set, and words that only show a guess about the setting
RECOGNISED = ["faux", "lazega", "add health", "addhealth", "magnolia", "mesa", "dixon", "desert", "ergm package", "statnet"]
GUESSED = ["school", "student", "adolescent", "friend", "grade", "race", "ethnic", "sex", "gender", "law", "firm", "partner",
           "office", "seniority", "age"]
WHOLE = {"mesa", "desert", "grade", "race", "sex", "law", "firm", "office", "age"}      # whole word (plural allowed)


def words_in_answers(anon):
    """Counts over all logged answers of the runs on one anonymized network: word -> number of answers containing it."""
    cnt, n = collections.Counter(), 0
    for p in sorted(glob.glob(str(ROOT / VARIANT / anon / "forge3" / "rep*" / "llm_calls" / "*.json"))):
        text = (json.load(open(p)).get("content") or "").lower()
        n += 1
        for w in RECOGNISED + GUESSED:
            if re.search(r"(?<![a-z])" + re.escape(w) + (r"s?(?![a-z])" if w in WHOLE else ""), text):
                cnt[w] += 1
    return cnt, n


def first_candidates(runs):
    return [s[0]["terms"] for s in runs if s and s[0].get("origin") == "llm_candidate1"]


def seed_check():
    """(d) for the second set: a specification fitted on the original network and on the anonymized network got the same
    seeds; is the search-time result the same?"""
    out = ["## (d) Check: the same specification on the original and on the anonymized network, same seeds", "",
           "Every specification fitted during search both on the original network (any method) and in these anonymized runs "
           "(terms put back). With the same seeds the two results should be the same number for number where the input to "
           "the estimator is the same. On Lazega partners the numeric attributes are standardized in the anonymized copy, "
           "so models with those terms follow another numerical path and agree only approximately (stated before the runs).", "",
           "| network | specifications fitted on both sides | q and BIC identical | same verdict (usable and adequate), numbers differ | "
           "verdict differs | largest difference in q among those not identical |", "|---|---|---|---|---|---|"]
    for net in NETS:
        orig, anon_v = {}, {}
        for m in [R.FORGE] + R.BASELINES + R.ABLATION:
            for steps in load_runs(net, m):
                for x in steps:
                    orig.setdefault(x["spec_hash"], x)
        for steps in load_runs(net, ANON):
            for x in steps:
                anon_v.setdefault(x["spec_hash"], x)
        same = close = diff = 0
        gap = []
        for h in set(orig) & set(anon_v):
            o, a = orig[h], anon_v[h]
            if (o["status"], o["q"], o["bic"]) == (a["status"], a["q"], a["bic"]):
                same += 1
                continue
            if (bool(o["eligible"]), bool(o.get("adequate"))) == (bool(a["eligible"]), bool(a.get("adequate"))):
                close += 1
            else:
                diff += 1
            if o["q"] is not None and a["q"] is not None:
                gap.append(abs(o["q"] - a["q"]))
        out.append(f"| {net} | {same + close + diff} | {same} | {close} | {diff} | {f'{max(gap):.3f}' if gap else '–'} |")
    out.append("")
    return out


def side_by_side(long):
    """(e) the two anonymized sets next to original Forge."""
    out = ["## (e) The two anonymized sets side by side", "",
           "First set: seeds derived from the anonymized network name. Second set: seeds of the original network. "
           "Level 1 Jaccard with the reference; reported models usable / adequate under S_eval-L (both seed blocks) out of 5; "
           "median max|z| of the usable reported models.", "",
           "| network | b | original Forge: Jaccard | usable | adequate | max abs z | first set: Jaccard | usable | adequate | max abs z | "
           "second set: Jaccard | usable | adequate | max abs z |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = collections.defaultdict(lambda: collections.Counter())
    for net in NETS:
        ref1 = mset(REF[net], level1)
        for b in (1, 7, 12):
            cells = []
            for m in (R.FORGE, FIRST, ANON):
                runs = load_runs(net, m)
                if b == 1:
                    terms = first_candidates(runs)
                    cells += [f(score([mset(t, level1) for t in terms], ref1)["jac"]), "–", "–", "–"]
                    tot[(m, b)]["jac"] += score([mset(t, level1) for t in terms], ref1)["jac"]
                    continue
                models = [reported(s, b) for s in runs]
                views = [long.view(net, x) if x else None for x in models]
                us = [v for v in views if v and v["eligible"]]
                ad = [v for v in us if v["adequate"]]
                j = score([mset(x["terms"], level1) if x else None for x in models], ref1)["jac"]
                tot[(m, b)]["jac"] += j
                tot[(m, b)]["usable"] += len(us)
                tot[(m, b)]["adequate"] += len(ad)
                tot[(m, b)]["n"] += len(runs)
                cells += [f(j), f"{len(us)}/{len(runs)}", f"{len(ad)}/{len(runs)}", f"{st.median(v['q'] for v in us):.1f}" if us else "–"]
            out.append(f"| {net} | {'first candidate' if b == 1 else b} | " + " | ".join(cells) + " |")
    for b in (1, 7, 12):
        cells = []
        for m in (R.FORGE, FIRST, ANON):
            t = tot[(m, b)]
            cells += [f"{t['jac'] / len(NETS):.2f}"] + (["–", "–", "–"] if b == 1 else [f"{t['usable']}/{t['n']}", f"{t['adequate']}/{t['n']}", "–"])
        out.append(f"| **all five (mean Jaccard, totals)** | {'first candidate' if b == 1 else b} | " + " | ".join(cells) + " |")
    out += ["", "Same first Stage I candidate in the two anonymized sets (same repetition, same LLM call seed, same prompt): "
            + ", ".join(f"{net} {sum(a == b for a, b in zip(first_candidates(load_runs(net, FIRST)), first_candidates(load_runs(net, ANON))))}/5"
                        for net in NETS) + ".", ""]
    return out


def main():
    long = R.Report("long")
    methods = [R.FORGE, ANON] + R.BASELINES
    n_runs = {net: len(load_runs(net, ANON)) for net in NETS}
    out = ["# RQ5: Forge on anonymized inputs (five RQ4 networks)" + (", second set: seeds of the original networks" if SEEDED else ""), ""]
    if SEEDED:
        out += ["**Second set (PROTOCOL change log 2026-11-16).** Same anonymized inputs as the first set "
                "(`analysis/rq5_anonymized.md`), but every search-time fit used the seeds that the same specification gets on "
                "the original network (`code/run_search_seedalias.py`; no frozen file changed). These runs therefore differ "
                "from the original Forge runs in the input only. Sections (a) to (c) are computed as for the first set; "
                "section (d) checks the seeds; section (e) puts the two sets side by side. Both sets are kept.", ""]
    out += ["Frozen Forge (same prompts, model and pipeline) was run on copies of the five networks in which the data set name, "
           "the description, the attribute names and the category labels were replaced by neutral ones "
           "(`code/make_anon.py`, PROTOCOL change log 2026-11-15). Node and edge counts and all statistics are the same. "
           "The reported models were put back on the original attribute names and evaluated on the original network under "
           "S_eval-L, like every other method. Description only: five networks, five repetitions each.", "",
           "Runs found: " + ", ".join(f"{net} {n_runs[net]}/5" for net in NETS) + ".", ""]

    # ---------------- (a) mechanism overlap ----------------
    out += ["## (a) Mechanism overlap with the published / generating model", "",
            "Same definitions as `analysis/rq4_mechanisms.md`. Level 1 = term family + attribute (primary); level 2 = coarser grouping.", ""]
    jac = {lv: {b: collections.defaultdict(dict) for b in (1, 7, 12)} for lv in (1, 2)}
    for net in NETS:
        ref1, ref2 = mset(REF[net], level1), mset(REF[net], level2)
        out += [f"### {net}", "", f"Reference, level 1 ({len(ref1)}): " + ", ".join(sorted(ref1)) + ".", "",
                "| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |",
                "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        rows = []
        for m in methods:
            runs = load_runs(net, m)
            if not runs:
                continue
            if m in (R.FORGE, ANON):
                first = first_candidates(runs)
                rows.append((R.NAMES[m] + ", first Stage I candidate (before any fit)", 1, None, first))
                jac[1][1][m][net] = score([mset(t, level1) for t in first], ref1)["jac"]
                jac[2][1][m][net] = score([mset(t, level2) for t in first], ref2)["jac"]
            for b in (7, 12):
                models = [reported(s, b) for s in runs]
                usable = sum(bool((v := long.view(net, x)) and v["eligible"]) for x in models if x)
                rows.append((R.NAMES[m], b, f"{usable}/{len(runs)}", [x["terms"] if x else None for x in models]))
                jac[1][b][m][net] = score([mset(t, level1) if t else None for t in rows[-1][3]], ref1)["jac"]
                jac[2][b][m][net] = score([mset(t, level2) if t else None for t in rows[-1][3]], ref2)["jac"]
        for name, b, usable, terms in rows:
            s1 = score([mset(t, level1) if t else None for t in terms], ref1)
            s2 = score([mset(t, level2) if t else None for t in terms], ref2)
            out.append(f"| {name} | {b} | {usable or '–'} | {s1['size']:.1f} | {f(s1['prec'])} | {f(s1['rec'])} | {f(s1['jac'])} | {s1['exact']}/{s1['n']} | "
                       f"{f(s2['prec'])} | {f(s2['rec'])} | {f(s2['jac'])} | {s2['exact']}/{s2['n']} |")
        for m in (R.FORGE, ANON):
            cnt, runs = collections.Counter(), load_runs(net, m)
            for s in runs:
                x = reported(s, 12)
                cnt.update(mset(x["terms"], level1) if x else [])
            out += ["", f"{R.NAMES[m]}, b = 12, mechanisms over {len(runs)} repetitions (level 1): "
                    + ("; ".join(f"{k} ×{v}" + ("" if k in ref1 else " (not in reference)")
                                 for k, v in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))) or "none")
                    + ". Reference mechanisms never reported: " + (", ".join(sorted(ref1 - set(cnt))) or "none") + "."]
        out.append("")

    out += ["### Summary: mean Jaccard over the five networks", "",
            "In brackets: on how many networks anonymized Forge is higher / equal / lower than that method.", ""]
    for lv in (1, 2):
        out += [f"**Level {lv}**" + (" (primary)" if lv == 1 else " (supplement)"), "",
                "| b | " + " | ".join(R.NAMES[m] for m in methods) + " |", "|---|" + "---|" * len(methods)]
        for b in (1, 7, 12):
            cells = []
            for m in methods:
                v = jac[lv][b][m]
                if not v:
                    cells.append("–")
                    continue
                mean = st.mean(v[n] for n in NETS if n in v)
                a = jac[lv][b][ANON]
                if m == ANON or not a:
                    cells.append(f"{mean:.2f}")
                else:
                    common = [n for n in NETS if n in v and n in a]
                    hi = sum(a[n] > v[n] for n in common)
                    eq = sum(a[n] == v[n] for n in common)
                    cells.append(f"{mean:.2f} ({hi} / {eq} / {len(common) - hi - eq})")
            out.append(f"| {'first candidate' if b == 1 else b} | " + " | ".join(cells) + " |")
        out.append("")
    out += ["Per network, level 1 Jaccard (original Forge → anonymized Forge; best baseline in brackets):", "",
            "| network | first candidate | b = 7 | b = 12 |", "|---|---|---|---|"]
    for net in NETS:
        cells = []
        for b in (1, 7, 12):
            o, a = jac[1][b][R.FORGE].get(net), jac[1][b][ANON].get(net)
            base = [jac[1][b][m][net] for m in R.BASELINES if net in jac[1][b][m]]
            cells.append(f"{f(o)} → {f(a)}" + (f" ({max(base):.2f})" if base else ""))
        out.append(f"| {net} | " + " | ".join(cells) + " |")
    out.append("")

    # ---------------- (b) fit under S_eval-L ----------------
    out += ["## (b) Reported models under S_eval-L", "",
            "Adequate reported models out of 5 (median BIC of the adequate ones; otherwise median max|z| of the usable ones). "
            "Mean rank: the 35 runs of the seven methods ranked together under the 6c order (1 = best).", ""]
    for b in (7, 12):
        out += [f"**b = {b}**", "", "| network | " + " | ".join(R.NAMES[m] for m in methods) + " |", "|---|" + "---|" * len(methods)]
        mean_rank = collections.defaultdict(list)
        total = collections.Counter()
        for net in NETS:
            ranks, _ = long.ranks(net, b, methods)
            cells = []
            for m in methods:
                runs = load_runs(net, m)
                if not runs:
                    cells.append("not run")
                    continue
                views = [long.view(net, reported(s, b)) for s in runs]
                total[m] += sum(bool(v and v["eligible"] and v["adequate"]) for v in views)
                mean_rank[m].append(ranks[m])
                cells.append(f"{long.adequate_cell(net, m, b)} [{ranks[m]:.1f}]")
            out.append(f"| {net} | " + " | ".join(cells) + " |")
        out.append("| **all five: adequate, mean of mean ranks** | "
                   + " | ".join(f"{total[m]}/{5 * len(mean_rank[m])} [{st.mean(mean_rank[m]):.1f}]" if mean_rank[m] else "–" for m in methods) + " |")
        out.append("")

    # ---------------- (c) supplement: did the LLM recognise the data? ----------------
    out += ["## (c) Supplement (added 2026-11-15 after the comparisons were fixed): words in the LLM's answers", "",
            "Number of logged answers (Stage I and Stage III, all repetitions) on the anonymized network that contain the word. "
            "The first list would show that the data set was recognised; the second only that the LLM guessed a setting. "
            "Short words (`age`, `race`, `sex`, `law`, `firm`, `grade`, `office`, `mesa`, `desert`) are matched as whole words, "
            "the others at the start of a word. Generic uses (for example `partner` for the other end of a tie) can still "
            "occur, so the answers themselves were read before any conclusion.", "",
            "| network (as shown to the LLM) | answers | data set recognised | setting guessed |", "|---|---|---|---|"]
    for net in NETS:
        anon, m = MAP[net]
        cnt, n = words_in_answers(anon)
        show = lambda ws: ", ".join(f"{w} ×{cnt[w]}" for w in ws if cnt[w]) or "none"
        out.append(f"| {net} ({m['dataset']}) | {n} | {show(RECOGNISED)} | {show(GUESSED)} |")
    out.append("")
    if SEEDED:
        out += seed_check() + side_by_side(long)
    # ---------------- (d) post hoc: same specification, the two sets of search seeds ----------------
    out += [] if SEEDED else ["## (d) Post hoc (added 2026-11-15 after the runs): the same specification under the two sets of search seeds", "",
            "Search-time seeds are derived from the network name, so the anonymized runs did not use the seeds of the original "
            "runs. The table takes every specification that was fitted during search both on the original network (any method) "
            "and on the anonymized network (terms put back), and compares the two verdicts. Differences here are due to the "
            "seeds only: the graph and the specification are the same.", "",
            "| network | specifications fitted under both | usable under both | original seeds only | anonymized seeds only | neither | "
            "first Stage I candidate of the anonymized runs: usable at search | the same candidates under the original seeds |",
            "|---|---|---|---|---|---|---|---|"]
    for net in ([] if SEEDED else NETS):
        orig, anon_v = {}, {}
        for m in [R.FORGE] + R.BASELINES + R.ABLATION:
            for steps in load_runs(net, m):
                for x in steps:
                    orig.setdefault(x["spec_hash"], bool(x["eligible"]))
        a_runs = load_runs(net, ANON)
        for steps in a_runs:
            for x in steps:
                anon_v.setdefault(x["spec_hash"], bool(x["eligible"]))
        common = set(orig) & set(anon_v)
        c = collections.Counter((orig[h], anon_v[h]) for h in common)
        firsts = [s[0] for s in a_runs]
        known = [x for x in firsts if x["spec_hash"] in orig]
        out.append(f"| {net} | {len(common)} | {c[(True, True)]} | {c[(True, False)]} | {c[(False, True)]} | {c[(False, False)]} | "
                   f"{sum(bool(x['eligible']) for x in firsts)}/{len(firsts)} | "
                   f"{sum(orig[x['spec_hash']] for x in known)}/{len(known)} usable (of the {len(known)} also fitted there) |")
    out.append("")
    if long.missing_keys:
        out += [f"**WARNING: {len(long.missing_keys)} reported models are not yet evaluated under S_eval-L (both seed blocks); "
                "they count as unusable above.**", ""]
    text = "\n".join(out) + "\n"
    OUT.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
