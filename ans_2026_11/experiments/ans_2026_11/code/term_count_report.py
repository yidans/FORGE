#!/usr/bin/env python3
"""Size of the reported models and whether they survive the independent re-evaluation (S_eval).

Descriptive only; uses finished runs and the existing S_eval results, fits nothing.
Unit: one reported model = (test network, method, repetition, budget b), chosen on the search
seeds by the adequacy-then-BIC order.  "Usable under S_eval" = eligible there (converged at
|t| <= 0.3 and simulated density within 25%).

  python3 code/term_count_report.py            -> analysis/term_count_vs_usability.md
"""
import collections, glob, json, statistics, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported

TEST = [n for n, v in fe.CONFIG["networks"].items() if v.get("class") == "small" and n not in fe.CONFIG["dev_networks"]]
METHODS = ["forge3", "llm_rand", "stepwise", "hill_null", "rand_rand", "random", "tpe"]
LABEL = {"forge3": "Forge", "llm_rand": "LLM Stage I + random edits", "stepwise": "stepwise", "hill_null": "hill climbing from null",
         "rand_rand": "random local search", "random": "random", "tpe": "TPE"}
ROOTS = [fe.EXP / "carc_results" / "main", fe.EXP / "runs" / fe.CONFIG["protocol_id"] / "main"]


def load():
    ev = {}
    for f in glob.glob(str(fe.EXP / "analysis" / f"reeval_{fe.CONFIG['protocol_id']}_*.jsonl")):
        for line in open(f):
            r = json.loads(line)
            ev[(r["network"], r["spec_hash"])] = r
    rows, seen = [], set()
    for root in ROOTS:
        for net in TEST:
            for m in METHODS:
                for p in sorted(glob.glob(str(root / net / m / "rep*" / "trajectory.jsonl"))):
                    P = Path(p)
                    key = (net, m, P.parent.name)
                    if key in seen or not (P.parent / "summary.json").exists():
                        continue
                    seen.add(key)
                    steps = [json.loads(l) for l in P.open()]
                    for b in (7, 12):
                        s = reported(steps, b)
                        if s is None:
                            continue
                        e = ev.get((net, s["spec_hash"]))
                        rows.append({"network": net, "method": m, "rep": P.parent.name, "b": b, "k": len(s["terms"]),
                                     "terms": s["terms"], "spec_hash": s["spec_hash"],
                                     "search_adequate": bool(s.get("adequate")),
                                     "eval_status": (e or {}).get("status", "MISSING"),
                                     "usable": bool((e or {}).get("eligible")),
                                     "eval_adequate": bool((e or {}).get("adequate")),
                                     "eval_t": (e or {}).get("max_abs_t")})
    return rows


def kbin(k):
    return "2" if k <= 2 else "3–4" if k <= 4 else "5–6" if k <= 6 else "7–8"


def share(rows, f=lambda r: r["usable"]):
    return f"{sum(map(f, rows))}/{len(rows)}" if rows else "—"


def main():
    rows = load()
    out = ["# 报告模型的项数与 S_eval 下是否可用（描述性统计，事后做的）", "",
           "单位：一个报告模型 =（测试网络，方法，重复，拟合次数 b），在搜索种子下按\"先合格再比 BIC\"选出。项数含 edges。",
           "\"可用\" = S_eval 独立重评下收敛（|t| ≤ 0.3）且模拟密度偏差在 25% 以内。10 个测试网络；同一模型在不同重复中被选中会重复计数。",
           "脚本：`code/term_count_report.py`。", ""]
    for b in (7, 12):
        sub = [r for r in rows if r["b"] == b]
        out += [f"## b = {b}", "", "### 各方法报告模型的项数分布", "",
                "| 方法 | 报告模型数 | 项数中位数 | 项数均值 | 2 项 | 3–4 项 | 5–6 项 | 7–8 项 | S_eval 下可用 | 不收敛 | 密度检查不过 |",
                "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for m in METHODS:
            rs = [r for r in sub if r["method"] == m]
            if not rs:
                continue
            ks = [r["k"] for r in rs]
            c = collections.Counter(kbin(k) for k in ks)
            st = collections.Counter(r["eval_status"] for r in rs)
            out.append(f"| {LABEL[m]} | {len(rs)} | {statistics.median(ks):g} | {statistics.mean(ks):.1f} | {c['2']} | {c['3–4']} | "
                       f"{c['5–6']} | {c['7–8']} | {share(rs)} | {st['NOT_CONVERGED']} | {st['DENSITY_REJECT']} |")
        out += ["", "### 项数与可用性（每格：S_eval 下可用的个数 / 报告模型数）", "",
                "| 项数 | Forge | LLM Stage I + 随机修改 | 五个 baseline 合计 |", "| --- | --- | --- | --- |"]
        base = [r for r in sub if r["method"] not in ("forge3", "llm_rand")]
        for kb in ("2", "3–4", "5–6", "7–8"):
            f = lambda rs: share([r for r in rs if kbin(r["k"]) == kb])
            out.append(f"| {kb} | {f([r for r in sub if r['method'] == 'forge3'])} | {f([r for r in sub if r['method'] == 'llm_rand'])} | {f(base)} |")
        out += ["", "### 按网络（每格：可用 / 报告模型数；≤4 项与 ≥5 项分开）", "",
                "| 网络 | Forge ≤4 项 | Forge ≥5 项 | baseline ≤4 项 | baseline ≥5 项 |", "| --- | --- | --- | --- | --- |"]
        for net in TEST:
            fr = [r for r in sub if r["network"] == net and r["method"] == "forge3"]
            br = [r for r in base if r["network"] == net]
            out.append(f"| {net} | {share([r for r in fr if r['k'] <= 4])} | {share([r for r in fr if r['k'] >= 5])} | "
                       f"{share([r for r in br if r['k'] <= 4])} | {share([r for r in br if r['k'] >= 5])} |")
        out.append("")
    # Stage III edit types actually fitted by Forge
    c = collections.Counter()
    for root in ROOTS:
        for net in TEST:
            for p in glob.glob(str(root / net / "forge3" / "rep*" / "trajectory.jsonl")):
                for line in open(p):
                    s = json.loads(line)
                    if s.get("origin") == "llm_edit":
                        c[((s.get("meta") or s).get("edit") or {}).get("edit_type") or "unknown"] += 1
    out += ["## Forge 在 Stage III 实际拟合的修改类型（10 个测试网络，全部重复）", "",
            "| 类型 | 次数 |", "| --- | --- |"] + [f"| {k} | {v} |" for k, v in c.most_common()] + [""]
    (fe.EXP / "analysis" / "term_count_vs_usability.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
