#!/usr/bin/env python3
"""RQ5 (PROTOCOL change log 2026-11-15): put the runs on the anonymized networks back on the original networks.

  anon_back.py [--root carc_results] [--tag anon]      (default root: runs/<protocol>)

--tag anonseed is the second set of anonymized runs (same inputs, seeds of the original network; run_search_seedalias.py):
<root>/anonseed/... -> <root>/anonseedback/<name>/forge3_anonseed/repN.

For every finished run <root>/anon/anon_<name>/forge3/repN this writes <root>/anonback/<name>/forge3_anon/repN with
trajectory.jsonl and summary.json in which every term carries the original attribute name and every spec_hash is the
hash of that specification in the original network's library.  Nothing else is changed: the search-time values in the
trajectory are the ones obtained on the anonymized network.  reeval_long.py then evaluates the reported models on the
original network (tag anonback), with the same seeds and cache as every other method.
"""
import argparse, glob, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe

ap = argparse.ArgumentParser()
ap.add_argument("--root", default=None)
ap.add_argument("--tag", default="anon")
a = ap.parse_args()
root = (fe.EXP / a.root) if a.root else (fe.EXP / "runs" / fe.CONFIG["protocol_id"])
MAP = json.loads((fe.EXP / "data" / "anon_map.json").read_text())

n = 0
for anon, m in MAP.items():
    sp = fe.space(m["original"])
    back = {f'"{new}"': f'"{old}"' for old, new in m["attributes"].items()}

    def terms_back(terms):
        out = []
        for t in terms:
            for new, old in back.items():
                t = t.replace(new, old)
            out.append(t)
        ordered, err = sp.normalize(out)
        assert not err and ordered == out, (anon, terms, out, err)     # same library order on both sides
        return out

    for p in sorted(glob.glob(str(root / a.tag / anon / "forge3" / "rep*" / "trajectory.jsonl"))):
        src = Path(p).parent
        if not (src / "summary.json").exists():
            continue
        steps = [json.loads(l) for l in (src / "trajectory.jsonl").open()]
        hmap = {}
        for s in steps:
            s["terms"] = terms_back(s["terms"])
            hmap[s["spec_hash"]] = sp.spec_hash(s["terms"])
        for s in steps:
            s["spec_hash"] = hmap[s["spec_hash"]]
            if s.get("best_hash") is not None:
                s["best_hash"] = hmap[s["best_hash"]]
        summary = json.loads((src / "summary.json").read_text())
        summary["network"], summary["method"], summary["anonymized_network"] = m["original"], "forge3_" + a.tag, anon
        if summary.get("best"):
            summary["best"]["terms"] = terms_back(summary["best"]["terms"])
            summary["best"]["spec_hash"] = hmap[summary["best"]["spec_hash"]]
        dst = root / (a.tag + "back") / m["original"] / ("forge3_" + a.tag) / src.name
        dst.mkdir(parents=True, exist_ok=True)
        (dst / "trajectory.jsonl").write_text("".join(json.dumps(s) + "\n" for s in steps))
        (dst / "summary.json").write_text(json.dumps(summary, indent=1))
        n += 1
print(f"{n} runs written under {root / (a.tag + 'back')}")
