#!/usr/bin/env python3
"""Prompt-fix validation on the five large networks (PROTOCOL change log 2026-11-17 11:44, experiment B).

  run_search_pf.py --networks caltech_36,... --methods forge3 --reps 3 --budget 7 --workers 3 --tag promptfix
  run_search_pf.py --show twitch_ru          # print what changes in the Stage I input of one network and stop

Same arguments as run_search.py, which this script calls.  No file of the frozen pipeline is changed (forge_eval.py,
methods.py, run_search.py, space.py, config.json stay byte-identical); two things are replaced in memory:

  1. Stage I input.  For every categorical attribute, each listed value gets the mean degree of the nodes with that
     value (undirected: mean_degree; directed: mean_indegree, mean_outdegree) and the attribute gets the mean over all
     nodes (degree_all_nodes).  Numbers only, from data/promptfix_degree_by_level.json (code/pf_degree_by_level.R).
     The attribute description shown in Stage III is unchanged.
  2. Stage III prompt, branch "current model is not adequate": the bullet OLD is replaced by NEW.  Nothing else.

Everything else is the frozen Forge: method forge3, model openai/gpt-5.4, same search and LLM seeds as the frozen
run of the same repetition, same evaluation and cache.  Run once; the prompt is not tuned afterwards.
"""
import copy, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
import llm
import methods
import run_search

LARGE = ["caltech_36", "email_eu_core", "college_msg", "bitcoin_alpha", "twitch_ru"]
DEG = json.loads((fe.EXP / "data" / "promptfix_degree_by_level.json").read_text())
OLD = "- attribute and covariate terms rarely repair a structural misfit on their own."
NEW = "- if structural terms have failed to estimate or to converge in the models evaluated so far, try attribute and covariate terms first."
ANCHOR = "replace a term that represents the wrong version of it;\n"       # the line before OLD in the frozen prompt

_stage1_messages, _stage3_prompt_v3 = methods.stage1_messages, methods.stage3_prompt_v3


def augment(context: dict) -> dict:
    """Copy of the context with the mean degree of every listed value of every categorical attribute."""
    add = DEG.get(context["dataset"]) or {}
    ctx = copy.deepcopy(context)
    for attr, info in add.items():
        node = ctx["attributes"]["node"][attr]
        node["degree_all_nodes"] = info["all_nodes"]
        for level in node["levels"]:
            s = info["levels"][str(level["level"])]
            assert s["nodes"] == level["count"], (context["dataset"], attr, level["level"])
            level.update({k: v for k, v in s.items() if k != "nodes"})
    return ctx


def stage1_messages(context, n_low=1, n_high=3):
    return _stage1_messages(augment(context), n_low, n_high)


def stage3_prompt_v3(run, incumbent, feedback):
    prompt = _stage3_prompt_v3(run, incumbent, feedback)
    if incumbent.get("adequate"):
        assert OLD not in prompt
        return prompt
    assert prompt.count(ANCHOR + OLD) == 1
    return prompt.replace(ANCHOR + OLD, ANCHOR + NEW)


def install():
    methods.stage1_messages = stage1_messages
    methods.stage3_prompt_v3 = stage3_prompt_v3


def main():
    if "--show" in sys.argv:
        net = sys.argv[sys.argv.index("--show") + 1]
        a, b = _stage1_messages(fe.context(net))[1]["content"], stage1_messages(fe.context(net))[1]["content"]
        import difflib
        d = [l for l in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=1)]
        print(f"{net}: Stage I input {len(a)} -> {len(b)} characters; {sum(l.startswith('+') and not l.startswith('+++') for l in d)} lines added, "
              f"{sum(l.startswith('-') and not l.startswith('---') for l in d)} removed")
        print("\n".join(d[:60]))
        return
    args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    assert args.get("--tag") == "promptfix" and args.get("--methods") == "forge3", "this runner is for --tag promptfix --methods forge3 only"
    assert set(args.get("--networks", "").split(",")) <= set(LARGE), "large networks only"
    assert llm.SETTINGS["model"] == "openai/gpt-5.4", "the model stays the frozen one"
    install()
    run_search.main()


if __name__ == "__main__":
    main()
