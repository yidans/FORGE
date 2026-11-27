#!/usr/bin/env python3
"""Collect every logged LLM call for deposit with the code (Zenodo).

  pack_llm_logs.py [--check]        ->  zenodo/llm_calls_manifest.csv
                                        zenodo/forge_llm_calls_reported.tar.gz     (runs/ and carc_results/)
                                        zenodo/forge_llm_calls_superseded.tar.gz   (archive/: development and superseded runs)
                                        zenodo/LLM_LOGS_README.md

Every call of every LLM method was written to <run directory>/llm_calls/<index>_<stage>.json when it was made
(code/llm.py): the full messages sent, the raw completion, the parsed JSON, the request settings, the model and provider
that answered, token usage, cost as charged, latency, and the transport attempts.  Nothing is regenerated here; the
files are copied as they are.  Re-run this script after the last experiment has been copied back from CARC.

Before anything is written the script scans every file for API keys, authorisation headers, user names and local
paths, and stops if it finds one.  --check does the inventory and the scan without writing the archives.
"""
import argparse, csv, hashlib, json, os, re, sys, tarfile
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "zenodo"
GROUPS = {"reported": ["runs", "carc_results"], "superseded": ["archive"]}
FORBIDDEN = re.compile(r"sk-or-|sk-ant-|Bearer\s|Authorization|OPENROUTER_API_KEY|yidans|toyhtoza|/home1/|/Users/|/scratch1/")


def describe(rel: Path) -> dict:
    """Run identity from the path: .../<tag>/<network>/<method>/rep<k>/llm_calls/<file>."""
    p = rel.parts
    i = p.index("llm_calls")
    return {"tag": "/".join(p[:i - 3]), "network": p[i - 3], "method": p[i - 2], "rep": p[i - 1], "call_file": p[i + 1]}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    rows, files, bad = [], {g: [] for g in GROUPS}, []
    for group, roots in GROUPS.items():
        for root in roots:
            for d, _, fs in os.walk(EXP / root):
                if os.path.basename(d) != "llm_calls":
                    continue
                for f in sorted(fs):
                    path = Path(d) / f
                    raw = path.read_text()
                    if FORBIDDEN.search(raw):
                        bad.append(str(path.relative_to(EXP)))
                    r = json.loads(raw); u = r.get("usage") or {}; s = r.get("settings") or {}
                    rel = path.relative_to(EXP)
                    rows.append({"group": group, "path": str(rel), **describe(rel), "model_requested": s.get("model"),
                                 "model_returned": r.get("model_returned"), "provider": r.get("provider"), "seed": s.get("seed"),
                                 "temperature": s.get("temperature"), "prompt_tokens": u.get("prompt_tokens"),
                                 "completion_tokens": u.get("completion_tokens"), "cost_usd": u.get("cost_usd"),
                                 "seconds": r.get("seconds"), "completion_returned": int(r.get("content") is not None),
                                 "parse_error": r.get("error") or "", "prompt_sha256": r.get("prompt_sha256"),
                                 "file_sha256": hashlib.sha256(raw.encode()).hexdigest()})
                    files[group].append(path)
    for g in GROUPS:
        sub = [r for r in rows if r["group"] == g]
        print(f"{g:11s} runs {len({(r['tag'], r['network'], r['method'], r['rep']) for r in sub}):5d}  calls {len(sub):6d}  "
              f"cost {sum(float(r['cost_usd'] or 0) for r in sub):8.2f} USD  without completion {sum(not r['completion_returned'] for r in sub)}")
        by = {}
        for r in sub:
            by.setdefault(r["model_requested"], [0, 0.0]); by[r["model_requested"]][0] += 1; by[r["model_requested"]][1] += float(r["cost_usd"] or 0)
        for m, (n, c) in sorted(by.items(), key=lambda kv: -kv[1][0]):
            print(f"            {m}: {n} calls, {c:.2f} USD")
    if bad:
        print(f"STOP: {len(bad)} files contain a forbidden pattern (key, header, user name or local path):"); print("\n".join(bad[:20])); sys.exit(1)
    print("scan: no API key, authorisation header, user name or local path in any call file")
    if a.check:
        return
    OUT.mkdir(exist_ok=True)
    with open(OUT / "llm_calls_manifest.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    for g, paths in files.items():
        with tarfile.open(OUT / f"forge_llm_calls_{g}.tar.gz", "w:gz") as tar:
            for p in paths:
                tar.add(p, arcname=str(p.relative_to(EXP)))
        print(f"wrote zenodo/forge_llm_calls_{g}.tar.gz ({(OUT / f'forge_llm_calls_{g}.tar.gz').stat().st_size / 1e6:.1f} MB, {len(paths)} files)")
    (OUT / "LLM_LOGS_README.md").write_text(README)


README = """# Logged LLM calls

Every call made by an LLM method in the experiments of protocol `ans-p5` is stored as one JSON file, written at the time of the call.

- `forge_llm_calls_reported.tar.gz`: the runs used in the paper (`runs/`: development networks and synthetic development sets, run on a laptop; `carc_results/`: test networks, synthetic test sets, large networks, model selection, anonymised networks, run on a cluster).
- `forge_llm_calls_superseded.tar.gz`: development runs under earlier protocol versions and runs that were repeated (`archive/`). They are not used for any reported number and are included for completeness.
- `llm_calls_manifest.csv`: one row per call, with the run it belongs to, the model requested and the model that answered, token counts, cost as charged, latency, and SHA-256 of the prompt and of the file.

Path of a call: `<location>/<tag>/<network>/<method>/rep<k>/llm_calls/<index>_<stage>.json`. `index` is the order of the call within the run; `stage` is `stage1` (candidate specifications), `stage3v3` (one refinement step) or `stage4` / `stage4v2` (interpretation of a reported model with prompt version v1 / v2; tags `stage4` and `stage4v2`, where `<method>` is the language model, `gpt54` or `sonnet55`, and `<k>` is the first run that reported the model) or `stage4v3` (final interpretation prompt: tags `stage4v3dev_i1`, `stage4v3dev_i2`, `stage4v3dev_i3` for the three development rounds on the development networks, `stage4v3` for the 52 test models of Forge, and `stage4v3val` for the models reported by the comparison methods on the test networks, where `<method>` is `<language model>-<method that reported the model>`).

Fields of a call file: `messages` (exactly what was sent), `content` (the raw completion), `parsed` (the JSON read from it, or null), `error` (why parsing failed, if it did), `settings` (model, temperature, top_p, max_tokens, seed), `model_returned` and `provider` (as reported by the API), `usage` (tokens and cost), `seconds`, `attempts` (transport attempts; a returned completion was never re-rolled), `parameters_dropped`, `response_id`, `prompt_sha256`.

A run can be replayed without calling the API: `code/llm.py` returns the stored completion when the messages of a call match the stored ones.
"""

if __name__ == "__main__":
    main()
