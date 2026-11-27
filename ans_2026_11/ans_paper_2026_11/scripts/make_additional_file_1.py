#!/usr/bin/env python3
"""Additional file 1: the prompts exactly as sent, taken from the logged language-model calls.

  python3 scripts/make_additional_file_1.py   ->  additional/additional_file_1_prompts.md

Stage I and a Stage III call with an adequate current model: Lazega partners, run 1.
A Stage III call with a current model that is not adequate: the first such call found on Faux Dixon High, run 1.
Reads experiments/ans_2026_11/carc_results/main/<network>/forge3/rep1/llm_calls/*.json; nothing is modified.
"""
import glob, json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RUNS = HERE.parent / "experiments" / "ans_2026_11" / "carc_results" / "main"


def calls(net):
    return [(Path(p).name, json.loads(Path(p).read_text())) for p in sorted(glob.glob(str(RUNS / net / "forge3" / "rep1" / "llm_calls" / "*.json")))]


def block(title, name, rec, net):
    out = [f"## {title}", "", f"Source: `carc_results/main/{net}/forge3/rep1/llm_calls/{name}`. Settings: `{json.dumps(rec['settings'])}`.", ""]
    for m in rec["messages"]:
        out += [f"**{m['role']} message**", "", "````text", m["content"], "````", ""]
    out += ["**Reply**", "", "````json", json.dumps(rec.get("parsed"), indent=2, ensure_ascii=False) if rec.get("parsed") else str(rec.get("content")), "````", ""]
    return out


lz = calls("lazega_partners")
dx = calls("faux_dixon")
s3_adequate = next((n, r) for n, r in lz if "stage3" in n and "The current model IS adequate" in r["messages"][-1]["content"])
s3_not = next((n, r) for n, r in dx if "stage3" in n and "The current model is NOT adequate" in r["messages"][-1]["content"])
out = ["# Additional file 1. Prompts of Forge as sent to the language model", "",
       "Each section reproduces one logged call: the messages sent and the reply received. The text outside the network-specific values "
       "(description, statistics, attributes, term library, fitted models) is the fixed prompt used for every network.", ""]
out += block("1. Stage I (Lazega partners, run 1)", lz[0][0], lz[0][1], "lazega_partners")
out += block("2. Stage III, current model adequate (Lazega partners, run 1)", s3_adequate[0], s3_adequate[1], "lazega_partners")
out += block("3. Stage III, current model not adequate (Faux Dixon High, run 1)", s3_not[0], s3_not[1], "faux_dixon")
(HERE / "additional" / "additional_file_1_prompts.md").write_text("\n".join(out) + "\n")
print(lz[0][0], s3_adequate[0], s3_not[0], len("\n".join(out)))
