#!/usr/bin/env python3
"""Summary of the longer-MCMC diagnostic (post hoc; see PROTOCOL.md change log 2026-11-12 22:04).

Joins, for every reported model on the diagnosed networks: the search-time evaluation, the
S_eval re-evaluation, and the two longer-MCMC re-estimates (s1 = S_eval seeds, s2 = independent
seeds).  Writes analysis/diag_long_report.md.
"""
import collections, glob, json, statistics, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_eval as fe
from analyze import reported

NETS = ["uk_faculty", "faux_dixon", "faux_magnolia"]
METHODS = ["forge3", "llm_rand", "stepwise", "hill_null", "rand_rand", "random", "tpe"]
LABEL = {"forge3": "Forge", "llm_rand": "LLM Stage I + 随机修改", "stepwise": "stepwise", "hill_null": "从空模型爬山",
         "rand_rand": "随机局部搜索", "random": "random", "tpe": "TPE"}
A = fe.EXP / "analysis"


def jl(path):
    return {(r["network"], r["spec_hash"]): r for r in map(json.loads, open(path))} if Path(path).exists() else {}


def short(terms):
    return " + ".join(t.replace("(decay=", "(").replace(", fixed=TRUE", "").replace('type="', "").replace('"', "") for t in terms)


def cell(r):
    if r is None:
        return "未完成"
    if r.get("status") == "TIMEOUT":
        return "超时"
    t = r.get("max_abs_t")
    ts = "精确" if t is None and r.get("converged") else ("—" if t is None else f"{t:.2f}" if t < 100 else f"{t:.0e}")
    if r.get("eligible"):
        return f"{'合格' if r.get('adequate') else '可用'}，max\\|z\\| {r['q']:.1f}，\\|t\\| {ts}"
    if r.get("status") == "DENSITY_REJECT":
        return f"密度不过（偏差 {100 * r['density_abs_rel_error']:.0f}%），\\|t\\| {ts}"
    if r.get("status") == "NOT_CONVERGED":
        return f"不收敛，\\|t\\| {ts}" + (f"，max\\|z\\| {r['q']:.1f}" if r.get("q") is not None else "")
    return str(r.get("status"))


def main():
    ev = {}
    for f in glob.glob(str(A / "reeval_ans-p5_*.jsonl")):
        ev.update(jl(f))
    s1, s2 = jl(A / "diag_long_s1.jsonl"), jl(A / "diag_long_s2.jsonl")
    rows = []
    for net in NETS:
        for m in METHODS:
            for p in sorted(glob.glob(str(fe.EXP / "carc_results" / "main" / net / m / "rep*" / "trajectory.jsonl"))):
                steps = [json.loads(l) for l in open(p)]
                for b in (7, 12):
                    s = reported(steps, b)
                    if s:
                        k = (net, s["spec_hash"])
                        rows.append({"network": net, "method": m, "rep": Path(p).parent.name, "b": b, "terms": s["terms"],
                                     "key": k, "search": s, "eval": ev.get(k), "s1": s1.get(k), "s2": s2.get(k)})
    ok = lambda r: bool(r and r.get("eligible"))
    adq = lambda r: bool(r and r.get("adequate"))
    fin = lambda r: r is not None
    out = ["# 长 MCMC 重估（诊断性补充，事后做的，不改变主结果）", "",
           "对象：UK faculty、Faux Dixon、Faux Magnolia 上所有方法在 b = 7、12 时的报告模型。设置见 PROTOCOL.md 变更记录 2026-11-12 22:04。",
           "s1 = 用 S_eval 的种子，s2 = 独立的种子块；两者的 MCMC 都是加长的。\"可用\" = 收敛（\\|t\\| ≤ 0.3）且密度偏差 ≤ 25%；\"合格\" = 可用且 GOF 检验不拒绝。",
           f"完成情况：s1 {len(s1)} 个模型，s2 {len(s2)} 个模型（共 {len({r['key'] for r in rows})} 个不同的报告模型）。", ""]
    out += ["## 1. S_eval 下不可用的模型，加长后怎样（按不同模型计）", "",
            "| 网络 | 来源 | S_eval 不可用的模型数 | 加长后两组种子都可用 | 只有一组可用 | 两组都不可用 | 未完成或超时 |", "| --- | --- | --- | --- | --- | --- | --- |"]
    groups = {"Forge": ["forge3"], "LLM Stage I + 随机修改": ["llm_rand"], "五个 baseline": METHODS[2:]}
    for net in NETS:
        for g, ms in groups.items():
            keys = {r["key"]: r for r in rows if r["network"] == net and r["method"] in ms and r["eval"] is not None and not ok(r["eval"])}
            c = collections.Counter()
            for r in keys.values():
                if not (fin(r["s1"]) and fin(r["s2"])) or "TIMEOUT" in (r["s1"]["status"], r["s2"]["status"]):
                    c["na"] += 1
                else:
                    c[ok(r["s1"]) + ok(r["s2"])] += 1
            out.append(f"| {net} | {g} | {len(keys)} | {c[2]} | {c[1]} | {c[0]} | {c['na']} |")
    out += ["", "## 2. S_eval 下可用的模型，加长后是否仍可用（按不同模型计）", "",
            "| 网络 | 来源 | S_eval 可用的模型数 | 两组都可用 | 只有一组可用 | 两组都不可用 | 未完成或超时 |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for net in NETS:
        for g, ms in groups.items():
            keys = {r["key"]: r for r in rows if r["network"] == net and r["method"] in ms and ok(r["eval"])}
            c = collections.Counter()
            for r in keys.values():
                if not (fin(r["s1"]) and fin(r["s2"])) or "TIMEOUT" in (r["s1"]["status"], r["s2"]["status"]):
                    c["na"] += 1
                else:
                    c[ok(r["s1"]) + ok(r["s2"])] += 1
            out.append(f"| {net} | {g} | {len(keys)} | {c[2]} | {c[1]} | {c[0]} | {c['na']} |")
    out += ["", "## 3. 各方法的报告模型（按重复计；每格：可用的重复数 / 合格的重复数 / 可用模型的 max\\|z\\| 中位数）", ""]
    for b in (7, 12):
        out += [f"### b = {b}", "", "| 网络 | 方法 | 报告模型数 | S_eval | 加长 s1 | 加长 s2 | 加长后两组都可用 |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for net in NETS:
            for m in METHODS:
                rs = [r for r in rows if r["network"] == net and r["method"] == m and r["b"] == b]
                if not rs:
                    continue

                def summ(key):
                    u = [r[key] for r in rs if ok(r[key])]
                    q = f"{statistics.median([x['q'] for x in u]):.1f}" if u else "—"
                    miss = sum(r[key] is None for r in rs)
                    return f"{len(u)} / {sum(adq(x) for x in u)} / {q}" + (f"（{miss} 个未完成）" if miss else "")
                both = sum(ok(r["s1"]) and ok(r["s2"]) for r in rs)
                out.append(f"| {net} | {LABEL[m]} | {len(rs)} | {summ('eval')} | {summ('s1')} | {summ('s2')} | {both} |")
        out.append("")
    out += ["## 4. Forge 的报告模型逐个列出", "",
            "| 网络 | 重复@b | 项数 | 模型 | 搜索时 | S_eval | 加长 s1 | 加长 s2 |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    seen = {}
    for r in rows:
        if r["method"] == "forge3":
            seen.setdefault(r["key"], {"r": r, "who": []})["who"].append(f"{r['rep'][3:]}@{r['b']}")
    for k, v in seen.items():
        r = v["r"]; s = r["search"]
        st = f"{'合格' if s.get('adequate') else '可用'}，max\\|z\\| {s['q']:.1f}，\\|t\\| " + ("精确" if s.get("max_abs_t") is None else f"{s['max_abs_t']:.2f}")
        out.append(f"| {r['network']} | {', '.join(v['who'])} | {len(r['terms'])} | {short(r['terms'])} | {st} | {cell(r['eval'])} | {cell(r['s1'])} | {cell(r['s2'])} |")
    out += ["", "## 5. 运行时间和未完成的模型", "",
            "单个模型的时限是 30 小时（6 小时 × 5 批 GOF 模拟）。到时限仍未结束的记为超时。", "",
            "| 网络 | 种子 | 已完成 | 运行时间中位数（小时） | 最长（小时） | 超过 1 小时的模型数 |", "| --- | --- | --- | --- | --- | --- |"]
    for net in NETS:
        for nm, d in (("s1", s1), ("s2", s2)):
            rt = [r.get("runtime_seconds", 0) / 3600 for k, r in d.items() if k[0] == net]
            if rt:
                out.append(f"| {net} | {nm} | {len(rt)} | {statistics.median(rt):.2f} | {max(rt):.1f} | {sum(x > 1 for x in rt)} |")
    miss = {}
    for r in rows:
        if r["s1"] is None or r["s2"] is None:
            miss.setdefault(r["key"], {"r": r, "who": []})["who"].append(f"{LABEL[r['method']]} {r['rep'][3:]}@{r['b']}")
    if miss:
        out += ["", "未完成的模型：", "", "| 网络 | 模型 | 谁报告的 | S_eval | 加长 s1 | 加长 s2 |", "| --- | --- | --- | --- | --- | --- |"]
        for k, v in miss.items():
            r = v["r"]
            out.append(f"| {r['network']} | {short(r['terms'])} | {'；'.join(v['who'])} | {cell(r['eval'])} | {cell(r['s1'])} | {cell(r['s2'])} |")
    (A / "diag_long_report.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
