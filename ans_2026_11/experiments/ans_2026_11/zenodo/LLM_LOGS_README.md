# Logged LLM calls

Every call made by an LLM method in the experiments of protocol `ans-p5` is stored as one JSON file, written at the time of the call.

- `forge_llm_calls_reported.tar.gz`: the runs used in the paper (`runs/`: development networks and synthetic development sets, run on a laptop; `carc_results/`: test networks, synthetic test sets, large networks, model selection, anonymised networks, run on a cluster).
- `forge_llm_calls_superseded.tar.gz`: development runs under earlier protocol versions and runs that were repeated (`archive/`). They are not used for any reported number and are included for completeness.
- `llm_calls_manifest.csv`: one row per call, with the run it belongs to, the model requested and the model that answered, token counts, cost as charged, latency, and SHA-256 of the prompt and of the file.

Path of a call: `<location>/<tag>/<network>/<method>/rep<k>/llm_calls/<index>_<stage>.json`. `index` is the order of the call within the run; `stage` is `stage1` (candidate specifications), `stage3v3` (one refinement step) or `stage4` / `stage4v2` (interpretation of a reported model with prompt version v1 / v2; tags `stage4` and `stage4v2`, where `<method>` is the language model, `gpt54` or `sonnet55`, and `<k>` is the first run that reported the model) or `stage4v3` (final interpretation prompt: tags `stage4v3dev_i1`, `stage4v3dev_i2`, `stage4v3dev_i3` for the three development rounds on the development networks, `stage4v3` for the 52 test models of Forge, and `stage4v3val` for the models reported by the comparison methods on the test networks, where `<method>` is `<language model>-<method that reported the model>`).

Fields of a call file: `messages` (exactly what was sent), `content` (the raw completion), `parsed` (the JSON read from it, or null), `error` (why parsing failed, if it did), `settings` (model, temperature, top_p, max_tokens, seed), `model_returned` and `provider` (as reported by the API), `usage` (tokens and cost), `seconds`, `attempts` (transport attempts; a returned completion was never re-rolled), `parameters_dropped`, `response_id`, `prompt_sha256`.

A run can be replayed without calling the API: `code/llm.py` returns the stored completion when the messages of a call match the stored ones.
