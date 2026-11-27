#!/usr/bin/env python3
"""Draw the data figures of the manuscript from the experiment outputs.

  python3 scripts/make_figures.py      (run from ans_paper_2026_11/)

Reads experiments/ans_2026_11/analysis/figures/anytime_curves.json (written by code/dump_anytime_curves.py),
analysis/report_batch2.md (17 test networks, 12 fits) and, for the case study, the trajectory of the first Forge
run on the Lazega partners network.  Writes figures/fig_efficiency.pdf, fig_networks.pdf, fig_roles.pdf,
fig_case.pdf (and .png previews) and figures/SOURCES.md.  No number is typed by hand.
Colours: six categorical slots of a palette checked for colour-vision deficiency; every series also has its own
line style or marker, so the figures read in greyscale.
"""
import json, re, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_tables as T

FIG = T.HERE / "figures"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#dddcd6"
STYLE = {"forge3": ("Forge", "#2a78d6", "-", 2.4, "o"), "stepwise": ("Forward selection", "#eb6834", "-", 1.4, None),
         "hill_null": ("Hill climbing", "#1baf7a", (0, (5, 2)), 1.4, None), "rand_rand": ("Random local search", "#eda100", (0, (3, 1, 1, 1)), 1.4, None),
         "random": ("Random sampling", "#e87ba4", (0, (1, 1.2)), 1.6, None), "tpe": ("TPE", "#008300", (0, (7, 2, 1, 2)), 1.4, None)}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8, "pdf.fonttype": 42})
SRC = []


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(FIG / f"{name}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def curves(ax, data, ymax, ylabel, forge_label, reach_methods=()):
    for m, (name, col, ls, lw, mk) in STYLE.items():
        y = data[m]
        x = range(1, len(y) + 1)
        ax.plot(x, y, color=col, linestyle=ls, linewidth=lw, marker=mk, markersize=3.6, markeredgecolor="white", markeredgewidth=0.6,
                label=name, zorder=3 if m == "forge3" else 2, solid_capstyle="round")
    f = data["forge3"]
    ax.axhline(f[-1], color="#2a78d6", linewidth=0.8, linestyle=(0, (1, 2)), zorder=1)
    ax.annotate(forge_label, xy=(len(f), f[-1]), xytext=(len(f) + 1.2, 0.94 * ymax), color=INK, fontsize=8, va="bottom")
    # Forge's endpoint is the reported fit budget; comparison labels mark their first fit at or above that level.
    ax.annotate(str(len(f)), xy=(len(f), f[-1]), xytext=(0, -13), textcoords="offset points",
                ha="center", va="top", color="#2a78d6", fontsize=8.5, fontweight="bold")
    for method in reach_methods:
        first = next(i + 1 for i, value in enumerate(data[method]) if value >= f[-1])
        value = data[method][first - 1]
        col = STYLE[method][1]
        ax.plot([first], [value], marker="o", markersize=4.6, markerfacecolor="white", markeredgecolor=col,
                markeredgewidth=1.2, linestyle="none", zorder=5, clip_on=False)
        ax.annotate(str(first), xy=(first, value), xytext=(-2 if first == 50 else 0, 12), textcoords="offset points",
                    ha="right" if first == 50 else "center", va="bottom", color=col, fontsize=8.5, fontweight="bold",
                    arrowprops={"arrowstyle": "-", "color": col, "linewidth": 0.7})
    ax.set_xlim(1, 50)
    ax.set_ylim(0, ymax)
    ax.set_xticks([1, 7, 12, 25, 50])
    ax.set_xlabel("Number of model fits")
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def fig_networks():
    ls = T.lines(T.B2)
    i = T.find(ls, f"### (B) Adequacy-then-BIC order, mean rank, 12 fits — {T.SET17} — S_eval-L", exact=True)
    end = T.find(ls, "### ", i + 1)
    data, blocks, j = {}, [], i
    while j < end:
        if ls[j].startswith("| network |"):
            ln, head, rows = T.table_at(ls, j)
            blocks.append([r[0] for r in rows])
            for r in rows:
                data[r[0]] = [re.search(r"(\d+)/(\d+).*\[([\d.]+)\]", c).groups() for c in r[1:]]
            j += len(rows) + 2
        j += 1
    order = [k for b in blocks for k in sorted(b, key=lambda k: (T.actors(k), T.TEST.index(k)))]
    n1 = len(blocks[0])
    ypos = [r + (0.6 if r >= n1 else 0) for r in range(len(order))]
    cmap = LinearSegmentedColormap.from_list("seq", ["#f1f0ec", "#cfe0f5", "#9cc0ea", "#5f9ade", "#2a78d6", "#134a8e"])
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 5.5), gridspec_kw={"width_ratios": [1.3, 1], "wspace": 0.07}, sharey=True)
    short = ["Forge", "Forward\nselection", "Hill\nclimbing", "Random\nlocal\nsearch", "Random\nsampling", "TPE"]
    for r, k in enumerate(order):
        for c, (ad, n, rk) in enumerate(data[k]):
            v = int(ad)
            a.add_patch(plt.Rectangle((c - 0.46, ypos[r] - 0.42), 0.92, 0.84, facecolor=cmap(v / 5), edgecolor="none"))
            a.text(c, ypos[r], str(v), ha="center", va="center", fontsize=8.5, color="white" if v >= 4 else INK, fontweight="bold" if c == 0 else "normal")
        ranks = [float(x[2]) for x in data[k]]
        b.plot([min(ranks[1:]), max(ranks[1:])], [ypos[r]] * 2, color=GRID, linewidth=2.2, solid_capstyle="round", zorder=1)
        b.scatter(ranks[1:], [ypos[r]] * 5, s=20, facecolor="white", edgecolor=MUTED, linewidth=0.9, zorder=2)
        b.scatter([ranks[0]], [ypos[r]], s=46, marker="D", facecolor="#2a78d6", edgecolor="white", linewidth=0.8, zorder=3)
    totals = [sum(int(data[k][c][0]) for k in order) for c in range(6)]
    runs_per_method = sum(int(data[k][0][1]) for k in order)
    total_y = max(ypos) + 1.4
    a.hlines(max(ypos) + 0.65, -0.46, 5.46, color=MUTED, linewidth=0.6)
    a.text(-0.7, total_y, f"Total adequate runs\n(out of {runs_per_method})",
           ha="right", va="center", fontsize=8.3, color=INK, fontweight="bold", linespacing=1.15)
    for c, total in enumerate(totals):
        a.text(c, total_y, str(total), ha="center", va="center", fontsize=9,
               color="#2a78d6" if c == 0 else INK, fontweight="bold")
    a.set_xlim(-0.6, 5.6)
    a.set_ylim(max(ypos) + 2.1, -0.65)
    a.set_xticks(range(6))
    a.set_xticklabels(short, fontsize=7.5)
    a.xaxis.tick_top()
    a.tick_params(axis="both", length=0)
    a.set_yticks(ypos)
    a.set_yticklabels([T.NET[k][0] for k in order], fontsize=8.3, color=INK)
    for s in a.spines.values():
        s.set_visible(False)
    a.set_title("(a) Adequate runs (out of 5)", fontsize=9, fontweight="bold", loc="left", pad=40)
    b.set_xlim(0.5, 30.5)
    b.set_xticks([1, 10, 20, 30])
    b.xaxis.tick_top()
    b.xaxis.set_label_position("top")
    b.set_xlabel("Rank among 30 runs (1 = best)", fontsize=8.3, labelpad=6)
    b.tick_params(axis="y", length=0)
    b.vlines([1, 10, 20, 30], -0.65, max(ypos) + 0.65, color=GRID, linewidth=0.6, zorder=0)
    b.set_axisbelow(True)
    b.spines["bottom"].set_visible(False)
    b.spines["left"].set_visible(False)
    b.spines["top"].set_visible(True)
    b.set_title("(b) Mean rank", fontsize=9, fontweight="bold", loc="left", pad=40)
    b.legend(handles=[Line2D([], [], marker="D", color="none", markerfacecolor="#2a78d6", markeredgecolor="white", markersize=7, label="Forge"),
                      Line2D([], [], marker="o", color="none", markerfacecolor="white", markeredgecolor=MUTED, markersize=5, label="Other search methods")],
             frameon=False, loc="lower right", fontsize=8, bbox_to_anchor=(1.0, -0.12), ncol=2, handletextpad=0.2, columnspacing=1.2)
    sep = (ypos[n1 - 1] + ypos[n1]) / 2
    for ax in (a, b):
        ax.axhline(sep, color=MUTED, linewidth=0.6, linestyle=(0, (2, 2)))
    a.text(-0.6, max(ypos) + 2.8, "Below the dashed line: no adequate model found by any method.", fontsize=7.8, color=MUTED, ha="left", va="center")
    save(fig, "fig_networks")
    SRC.append(f"| `fig_networks` | `analysis/{T.B2}` | {i + 1}-{end} | 17 test networks, 12 fits: adequate runs and mean ranks (the cells of Table tab_real) |")

# ---------------------------------------------------------------- Figure: search efficiency (two panels)
def fig_efficiency(d):
    n = d["real"]["runs"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.25), gridspec_kw={"wspace": 0.27})
    curves(a, d["synthetic"]["exact"], 60, "Networks with exact recovery (out of 60)", f"Forge: {d['synthetic']['exact']['forge3'][-1]} networks in 12 fits", reach_methods=("stepwise", "hill_null"))
    curves(b, d["real"]["adequate"], 30, f"Adequate runs (out of {n})", f"Forge: {d['real']['adequate']['forge3'][-1]} adequate runs in 12 fits", reach_methods=("tpe", "rand_rand"))
    a.set_title("(a) Recovery of generating effects", fontsize=9, fontweight="bold", loc="left", pad=6)
    b.set_title("(b) Adequate models on test networks", fontsize=9, fontweight="bold", loc="left", pad=6)
    h, l = a.get_legend_handles_labels()
    fig.legend(h, l, frameon=False, ncol=6, loc="lower center", bbox_to_anchor=(0.5, 0.97), fontsize=8, handlelength=2.6, columnspacing=1.3)
    save(fig, "fig_efficiency")
    SRC.append("| `fig_efficiency` | `analysis/figures/anytime_curves.json` | keys `synthetic`, `real` | (a) exact recovery by number of fits, 60 simulated networks; (b) adequate reported models by number of fits, ten test networks |")


# ---------------------------------------------------------------- Figure: proposals, feedback and descriptions (RQ3)
DESC = {"con": ("Consistent", "#1baf7a", "o"), "neu": ("Neutral", "#52514e", "s"), "mis": ("Misleading", "#eb6834", "^")}


def wilson(k, n, z=1.959964):
    """Wilson 95% interval for a proportion k/n, returned as counts out of n."""
    p = k / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / den
    return n * (mid - half), n * (mid + half)


def fig_roles(d):
    N = 60
    ls = T.lines("recovery_syntest.md")
    i0 = T.find(ls, "```")
    rec = {}
    for j in range(i0 + 2, T.find(ls, "```", i0 + 1)):
        p = ls[j].split()
        rec[(p[0], p[1], int(p[2]))] = p
    num = lambda cell: int(cell.split("/")[0])
    steps = {c: [rec[("forge3:stage1", c, 1)], rec[("forge3", c, 7)], rec[("forge3", c, 12)]] for c in DESC}
    unrel = {c: [num(r[7]) for r in steps[c]] for c in DESC}          # first proposal, 7 fits, 12 fits
    exact = {c: [num(r[4]) for r in steps[c]] for c in DESC}
    lb = T.lines("recovery_syntest_budget.md")
    ln, head, rows = T.table_at(lb, T.find(lb, "## 3. Ablation"))
    ab = {(r[0], int(r[1])): num(r[3]) for r in rows}
    ab_unrel = {(r[0], int(r[1])): num(r[6]) for r in rows}
    K_RR, K_LR, K_F = "random local search (random start + random edits)", "LLM start + random edits", "Forge (LLM start + LLM edits)"
    variants = [(K_RR, "Random proposals,\nrandom revisions"), (K_LR, "LLM proposals,\nrandom revisions"), (K_F, "LLM proposals,\nguided revisions\n(Forge)")]
    rand_unrel = [ab_unrel[(K_LR + ", first Stage I candidate", 1)], ab_unrel[(K_LR, 7)], ab_unrel[(K_LR, 12)]]
    best_other = max(d["synthetic"]["exact"][m][11] for m in STYLE if m != "forge3")
    assert ab[(K_F, 12)] == exact["neu"][2] == d["synthetic"]["exact"]["forge3"][11] and ab[(K_F, 7)] == exact["neu"][1]
    la = T.lines("stage3_acceptance.md")
    frac = lambda cell: tuple(int(v) for v in cell.split()[0].split("/"))
    _, _, rf = T.table_at(la, T.find(la, "## Forge (edits proposed"))
    ln_acc, _, rr = T.table_at(la, T.find(la, "## Random single edits"))
    row_f = next(r for r in rf if r[0] == "synthetic 120 nodes, neutral description")
    row_r = next(r for r in rr if r[0] == "LLM start + random edits, synthetic 120 nodes, neutral")
    acc = {"Remove a term": (frac(row_f[6]), frac(row_r[6])), "Replace a term": (frac(row_f[7]), frac(row_r[7])), "Add a term": (frac(row_f[5]), frac(row_r[5]))}
    BLUE, GREY = "#2a78d6", "#b9b8b2"

    fig, axs = plt.subplots(2, 2, figsize=(7.4, 5.25), gridspec_kw={"width_ratios": [1, 1], "wspace": 0.62, "hspace": 0.62})
    (a, b), (c, e) = axs

    def hbars(ax, items, first=None):
        """items: (y, value at 12 fits, value at 7 fits, colour, bold); bar = 12 fits with Wilson interval, circle = 7 fits."""
        for y, v12, v7, col, bold in items:
            ax.barh(y, v12, height=0.56, color=col, zorder=2)
            lo, hi = wilson(v12, N)
            ax.plot([lo, hi], [y, y], color=INK, linewidth=0.9, zorder=4, solid_capstyle="butt")
            for xx in (lo, hi):
                ax.plot([xx, xx], [y - 0.09, y + 0.09], color=INK, linewidth=0.9, zorder=4)
            ax.plot([v7], [y - 0.17], marker="o", markersize=4.6, markerfacecolor="white", markeredgecolor=INK, markeredgewidth=0.9, linestyle="none", zorder=5)
            ax.text(hi + 1.4, y, str(v12), va="center", ha="left", fontsize=8.5, color=INK, fontweight="bold" if bold else "normal")
        if first:
            for y, v1 in first:
                ax.plot([v1], [y + 0.17], marker="D", markersize=3.8, markerfacecolor="white", markeredgecolor=INK, markeredgewidth=0.9, linestyle="none", zorder=5)
        ax.set_xlim(0, N)
        ax.set_xticks([0, 20, 40, 60])
        ax.set_xlabel("Networks with exact recovery (out of 60)", fontsize=8)
        ax.tick_params(axis="y", length=0)
        ax.grid(axis="x", color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)

    # (a) what guided proposals and guided revisions add (neutral description)
    ys = [2, 1, 0]
    hbars(a, [(y, ab[(k, 12)], ab[(k, 7)], BLUE if k == K_F else GREY, k == K_F) for y, (k, _) in zip(ys, variants)])
    a.set_yticks(ys)
    a.set_yticklabels([n for _, n in variants], fontsize=7.6, color=INK)
    a.set_ylim(-0.5, 2.5)
    a.text(59.5, 1.5, f"+{ab[(K_LR, 12)] - ab[(K_RR, 12)]} with LLM proposals", ha="right", va="center", fontsize=7.4, color=INK, style="italic")
    a.text(59.5, 0.5, f"+{ab[(K_F, 12)] - ab[(K_LR, 12)]} with guided revisions", ha="right", va="center", fontsize=7.4, color=INK, style="italic")
    a.set_title("(a) Contribution of proposals and revisions", fontsize=9, fontweight="bold", loc="left", pad=8)

    # (b) revisions accepted by type: guided against random revisions (neutral description)
    for y, (name, (f, r)) in zip([2, 1, 0], acc.items()):
        for dy, (k, n), col, bold in ((0.19, f, BLUE, True), (-0.19, r, GREY, False)):
            b.barh(y + dy, 100 * k / n, height=0.34, color=col, zorder=2)
            b.text(1.03, y + dy, f"{k} of {n}", va="center", ha="left", fontsize=7.6, color=INK, fontweight="bold" if bold else "normal", transform=b.get_yaxis_transform(), clip_on=False)
    b.set_yticks([2, 1, 0])
    b.set_yticklabels(list(acc), fontsize=7.8, color=INK)
    b.set_ylim(-0.55, 3.25)
    b.set_xlim(0, 100)
    b.set_xticks([0, 25, 50, 75, 100])
    b.set_xlabel("Fitted revisions accepted (%)", fontsize=8)
    b.tick_params(axis="y", length=0)
    b.grid(axis="x", color=GRID, linewidth=0.6)
    b.set_axisbelow(True)
    from matplotlib.patches import Patch
    b.legend(handles=[Patch(color=BLUE, label="Guided revisions (Forge)"), Patch(color=GREY, label="Random revisions")], frameon=False, fontsize=7.4,
             loc="upper right", bbox_to_anchor=(1.03, 1.03), handlelength=1.1, handletextpad=0.5, labelspacing=0.3)
    b.set_title("(b) Revision acceptance rates", fontsize=9, fontweight="bold", loc="left", pad=8)

    # (c) unrelated attributes over the search, by description, and with random revisions
    xs = [0, 1, 2]
    series = [(DESC[k][0], unrel[k], DESC[k][1], DESC[k][2], "-", True) for k in DESC] + [("Neutral, random\nrevisions", rand_unrel, MUTED, "D", (0, (3, 2)), False)]
    for name, y, col, mk, lsty, filled in series:
        c.plot(xs, y, color=col, linewidth=1.8 if filled else 1.3, linestyle=lsty, marker=mk, markersize=6 if filled else 5, markerfacecolor=col if filled else "white",
               markeredgecolor="white" if filled else col, markeredgewidth=0.8 if filled else 1.1, zorder=3 if filled else 2)

    def spread(vals, gap):
        out, last = {}, None
        for key, v in sorted(vals.items(), key=lambda kv: kv[1]):
            yy = v if last is None else max(v, last + gap)
            out[key] = yy
            last = yy
        return out
    left = spread({s[0]: s[1][0] for s in series}, 2.8)
    right = spread({s[0]: s[1][2] for s in series}, 2.3)
    for name, y, *_ in series:
        c.annotate(str(y[0]), xy=(0, y[0]), xytext=(-0.13, left[name]), ha="right", va="center", fontsize=8.2, color=INK,
                   arrowprops={"arrowstyle": "-", "color": MUTED, "linewidth": 0.5}, zorder=4)
        c.text(2.13, right[name], f"{y[2]}  {name}", ha="left", va="center", fontsize=7.8, color=INK, linespacing=1.0)
    c.set_xlim(-0.45, 3.75)
    c.set_ylim(-1.5, 27)
    c.set_xticks(xs)
    c.set_xticklabels(["First\nproposal", "After\n7 fits", "After\n12 fits"], fontsize=8, color=INK)
    c.set_yticks([0, 10, 20])
    c.set_ylabel("Models containing an unrelated\nattribute (out of 60)", fontsize=8)
    c.grid(axis="y", color=GRID, linewidth=0.6)
    c.set_axisbelow(True)
    c.tick_params(axis="x", length=0)
    c.set_title("(c) Unrelated attributes during refinement", fontsize=9, fontweight="bold", loc="left", pad=8)

    # (d) exact recovery under the three descriptions
    hbars(e, [(y, exact[k][2], exact[k][1], DESC[k][1], False) for y, k in zip(ys, DESC)], first=[(y, exact[k][0]) for y, k in zip(ys, DESC)])
    e.axvline(best_other, color=INK, linewidth=0.9, linestyle=(0, (4, 2)), zorder=3)
    e.text(2.0, 2.65, f"Best method without LLMs: {best_other}", ha="left", va="bottom", fontsize=7.2, color=INK,
           bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.8})
    e.set_yticks(ys)
    e.set_yticklabels([f"{DESC[k][0]}\ndescription" for k in DESC], fontsize=7.8, color=INK)
    e.set_ylim(-0.5, 3.15)
    e.set_title("(d) Influence of domain information", fontsize=9, fontweight="bold", loc="left", pad=8)

    key = [Patch(facecolor=GREY, label="After 12 fits"),
           Line2D([], [], color=INK, linewidth=0.9, marker="|", markersize=5, label="95% interval"),
           Line2D([], [], linestyle="none", marker="o", markersize=4.6, markerfacecolor="white", markeredgecolor=INK, label="After 7 fits"),
           Line2D([], [], linestyle="none", marker="D", markersize=3.8, markerfacecolor="white", markeredgecolor=INK, label="First proposal (d only)")]
    fig.legend(handles=key, title="Panels (a) and (d):", ncol=5, frameon=False, fontsize=7.6, title_fontsize=7.6, loc="lower center", bbox_to_anchor=(0.5, -0.045),
               columnspacing=1.6, handletextpad=0.5, alignment="center")
    save(fig, "fig_roles")
    SRC.append(f"| `fig_roles` | `analysis/recovery_syntest_budget.md`; `analysis/recovery_syntest.md`; `analysis/stage3_acceptance.md`; `analysis/figures/anytime_curves.json` | section 3 (from line {ln}); first code block; rows for the 120-actor networks under the neutral description (second table from line {ln_acc}); key `synthetic` | (a) exact recovery after 7 and 12 fits for three variants, with Wilson 95% intervals at 12 fits; (b) accepted and fitted revisions by type, guided and random; (c) networks whose model contains an unrelated attribute at the first proposal, after 7 and after 12 fits, by description and with random revisions; (d) exact recovery by description at the first proposal, after 7 and after 12 fits, with the best method without a language model |")
    return ab, unrel, exact, best_other, acc, rand_unrel, {k: wilson(v, N) for k, v in (("9", 9), ("16", 16), ("47", 47), ("48", 48), ("38", 38))}


# ---------------------------------------------------------------- Figure: case study in four panels
OFFICE = {"1": "#4c6ef5", "2": "#f08c00", "3": "#12b886"}


def fig_case():
    p = T.EXP / "carc_results" / "main" / "lazega_partners" / "forge3" / "rep1" / "trajectory.jsonl"
    rows = [json.loads(l) for l in open(p)]
    assert len(rows) == 12 and all(r["eligible"] and r["adequate"] for r in rows)
    bic = [r["bic"] for r in rows]
    kept = [r["best_hash"] == r["spec_hash"] for r in rows]
    cur = [r["best_bic"] for r in rows]
    D = FIG / "data"
    net = json.loads((D / "lazega_partners_network.json").read_text())
    lay = json.loads((D / "lazega_partners_layout.json").read_text())
    gof = json.loads((D / "lazega_run1_gof_sim.json").read_text())
    ev = json.loads((D / "lazega_run1_final_eval.json").read_text())
    ctx = json.loads((T.EXP / "data" / "contexts" / "lazega_partners.json").read_text())["attributes"]["node"]
    assert ev["terms"] == rows[4]["terms"] and kept[4]

    fig = plt.figure(figsize=(7.4, 6.5))
    gs = fig.add_gridspec(2, 20, height_ratios=[1.08, 1], hspace=0.5, wspace=0.0)
    # (a) observed network
    a = fig.add_subplot(gs[0, 0:8])
    pos = {int(k): v for k, v in lay["positions"].items()}
    for i, n in enumerate(lay["isolates"]):
        pos[n] = (0.93 - 0.09 * i, -0.09)
    att = {i + 1: v for i, v in enumerate(net["nodes"])}
    same = 0
    for u, v in net["edges"]:
        w = att[u]["Office"] == att[v]["Office"]
        same += w
        a.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color="#6f6e69" if w else "#c4c3bd", linewidth=0.75 if w else 0.55, zorder=1 if w else 0)
    for n, v in att.items():
        a.scatter(*pos[n], s=34, marker="o" if v["Practice"] == "1" else "s", color=OFFICE[v["Office"]], edgecolor="white", linewidth=0.7, zorder=3)
    share = ctx["Office"]["within_group_edge_fraction"]
    assert abs(same / len(net["edges"]) - share) < 1e-9
    a.set_xlim(-0.06, 1.06)
    a.set_ylim(-0.42, 1.05)
    a.axis("off")
    hs = [Line2D([], [], marker="o", color="none", markerfacecolor=OFFICE[k], markeredgecolor="white", markersize=6.5, label=f"Office {k}") for k in "123"]
    hs += [Line2D([], [], color="none", label=" "),
           Line2D([], [], marker="o", color="none", markerfacecolor=MUTED, markeredgecolor="white", markersize=6.5, label="Practice 1"),
           Line2D([], [], marker="s", color="none", markerfacecolor=MUTED, markeredgecolor="white", markersize=6, label="Practice 2"),
           Line2D([], [], color="#6f6e69", linewidth=1.2, label="Tie within an office"), Line2D([], [], color="#c4c3bd", linewidth=1.2, label="Tie between offices")]
    a.legend(handles=hs, frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.5, -0.1), fontsize=7.3, handletextpad=0.3, columnspacing=0.9, labelspacing=0.3)
    a.text(0.5, 1.07, f"{round(100 * share)}% of collaboration ties are within the same office\n({round(100 * ctx['Office']['expected_chance_within_group_baseline'])}% expected without regard to office)",
           ha="center", va="bottom", fontsize=7.6, color=INK, transform=a.transData)
    a.set_title("(a) Observed network", fontsize=9, fontweight="bold", loc="left", pad=30)
    # (b) search path
    b = fig.add_subplot(gs[0, 10:20])
    x = list(range(1, 13))
    b.step(x + [12.6], cur + [cur[-1]], where="post", color="#2a78d6", linewidth=2.0, zorder=2, label="Current model")
    b.scatter([q for q, k in zip(x, kept) if not k], [q for q, k in zip(bic, kept) if not k], s=28, facecolor="white", edgecolor=MUTED, linewidth=1.0, zorder=3, label="Not retained")
    b.scatter([q for q, k in zip(x, kept) if k], [q for q, k in zip(bic, kept) if k], s=42, facecolor="#2a78d6", edgecolor="white", linewidth=0.8, zorder=4, label="Retained")
    b.axvline(3.5, ymin=0.28, color=MUTED, linewidth=0.6, linestyle=(0, (2, 2)))
    b.text(2.0, max(bic) + 3.0, "Initial\ncandidates", ha="center", va="center", fontsize=7.8, color=MUTED, linespacing=1.0)
    b.text(8.0, max(bic) + 3.0, "Guided refinement", ha="center", fontsize=7.8, color=MUTED)
    for k, off in ((0, (6, 5)), (3, (6, 5)), (4, (7, 5))):
        assert kept[k]
        b.annotate(f"{bic[k]:.1f}", xy=(x[k], bic[k]), xytext=off, textcoords="offset points", fontsize=7.8, color=INK, fontweight="bold")
    b.text(0.75, min(bic) - 2.6, "Fit 1: Published specification with a degree term\nFit 4: Degree term removed\nFit 5: Office main effect added",
           ha="left", va="top", fontsize=7.2, color=INK, linespacing=1.3)
    b.set_xlim(0.5, 12.8)
    b.set_ylim(min(bic) - 13, max(bic) + 6)
    b.set_xticks(x)
    b.set_xlabel("Fit", fontsize=8)
    b.set_ylabel("BIC", fontsize=8)
    b.grid(axis="y", color=GRID, linewidth=0.6)
    b.set_axisbelow(True)
    b.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=7.6, columnspacing=1.1, handletextpad=0.3)
    b.set_title("(b) Specification and refinement", fontsize=9, fontweight="bold", loc="left", pad=30)
    # (c) goodness of fit: observed against 500 networks simulated from the reported model
    import numpy as np
    n_act = len(net["nodes"])
    n_dy = n_act * (n_act - 1) // 2
    panels = [("degree", "Degree", "Share of partners", lambda m: m / n_act, 0),
              ("esp", "Shared partners\nper tie", "Share of ties", lambda m: m / np.maximum(m.sum(axis=-1, keepdims=True), 1), 0),
              ("distance", "Shortest-path\ndistance", "Share of pairs", lambda m: m / n_dy, 1)]
    gb = gs[1, :].subgridspec(1, 4, width_ratios=[1, 1, 1, 0.95], wspace=0.6)
    axes = []
    for j, (key, xl, yl, norm, start) in enumerate(panels):
        ax = fig.add_subplot(gb[0, j])
        sim = np.array(gof["simulated"][key], dtype=float)
        obs = np.array(gof["observed"][key], dtype=float)
        if key == "distance":                     # last bin: pairs that are not connected
            keep = [k for k in range(sim.shape[1] - 1) if obs[k] > 0 or np.percentile(sim[:, k], 97.5) > 0]
            cols = list(range(0, max(keep) + 1)) + [sim.shape[1] - 1]
            xs = list(range(1, max(keep) + 2)) + [max(keep) + 3]
        else:
            top = max(k for k in range(sim.shape[1]) if obs[k] > 0 or np.percentile(sim[:, k], 97.5) > 0)
            cols = list(range(0, top + 1))
            xs = cols
        ps, po = norm(sim)[:, cols], norm(obs[None, :])[0, cols]
        lo, md, hi = np.percentile(ps, 2.5, axis=0), np.percentile(ps, 50, axis=0), np.percentile(ps, 97.5, axis=0)
        segs = [(0, len(xs))] if key != "distance" else [(0, len(xs) - 1), (len(xs) - 1, len(xs))]
        for s0, s1 in segs:
            sl = slice(s0, s1)
            if s1 - s0 > 1:
                ax.fill_between(xs[sl], lo[sl], hi[sl], color="#cfe0f5", linewidth=0, zorder=1)
                ax.plot(xs[sl], md[sl], color="#2a78d6", linewidth=1.3, zorder=2)
                ax.plot(xs[sl], po[sl], color=INK, linewidth=1.0, marker="o", markersize=3.2, zorder=3)
            else:
                ax.plot([xs[s0]] * 2, [lo[s0], hi[s0]], color="#cfe0f5", linewidth=5, solid_capstyle="butt", zorder=1)
                ax.plot([xs[s0] - 0.3, xs[s0] + 0.3], [md[s0]] * 2, color="#2a78d6", linewidth=1.3, zorder=2)
                ax.plot([xs[s0]], [po[s0]], color=INK, marker="o", markersize=3.2, zorder=3)
        if key == "distance":
            ax.set_xticks(xs)
            ax.set_xticklabels([str(v) for v in xs[:-1]] + ["No path"], fontsize=7.2)
        else:
            ax.set_xticks(list(range(0, max(xs) + 1, 5 if max(xs) > 12 else 2)))
        ax.set_ylim(0, None)
        ax.tick_params(labelsize=7.2)
        ax.set_xlabel(xl, fontsize=8)
        ax.set_ylabel(yl, fontsize=7.8, labelpad=2)
        ax.grid(axis="y", color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        axes.append(ax)
    pv = sorted([ev["s1"]["gof_p"], ev["s2"]["gof_p"]])
    axes[0].set_title("(c) Does the model reproduce the network?", fontsize=9, fontweight="bold", loc="left", pad=30)
    axes[1].legend(handles=[Line2D([], [], color=INK, linewidth=1.0, marker="o", markersize=3.2, label="Observed"),
                            Line2D([], [], color="#2a78d6", linewidth=1.3, label="Simulation median"),
                            plt.Rectangle((0, 0), 1, 1, color="#cfe0f5", label="95% simulation interval")],
                   frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=7.6, columnspacing=1.1, handletextpad=0.4)
    # (d) estimates: published specification and the model reported by Forge
    dd = fig.add_subplot(gb[0, 3])
    labs = [("gwesp.fixed.0.5", "Shared\ncollaborators"), ("nodematch.Office", "Same\noffice"), ("nodematch.Practice", "Same\npractice"),
            ("nodefactor.Office.2", "Office 2\n(vs. office 1)"), ("nodefactor.Office.3", "Office 3\n(vs. office 1)")]
    for i, (k, lab) in enumerate(labs):
        y = len(labs) - 1 - i
        for src, dy, fc, ec in (("published_s1", 0.16, "white", MUTED), ("s1", -0.16, "#2a78d6", "#2a78d6")):
            if k in ev[src]["coefficients"]:
                e, s = ev[src]["coefficients"][k], ev[src]["standard_errors"][k]
                dd.plot([e - 1.96 * s, e + 1.96 * s], [y + dy] * 2, color=ec, linewidth=1.3, zorder=2, solid_capstyle="round")
                dd.scatter([e], [y + dy], s=30, facecolor=fc, edgecolor=ec, linewidth=1.1, zorder=3)
    dd.axhspan(-0.5, 1.5, color="#f1f0ec", zorder=0, linewidth=0)
    dd.text(2.12, 1.4, "Added by Forge", ha="right", va="top", fontsize=7.0, color=MUTED, style="italic")
    dd.axvline(0, color=MUTED, linewidth=0.7)
    dd.set_yticks(range(len(labs)))
    dd.set_yticklabels([l for _, l in labs][::-1], fontsize=7.1, color=INK)
    dd.set_ylim(-0.5, len(labs) - 0.5)
    dd.set_xlim(-0.2, 2.2)
    dd.set_xticks([0, 1, 2])
    dd.tick_params(axis="y", length=0)
    dd.tick_params(axis="x", labelsize=7.2)
    dd.set_xlabel("Coefficient estimate\n(95% interval)", fontsize=8)
    dd.grid(axis="x", color=GRID, linewidth=0.6)
    dd.set_axisbelow(True)
    dd.legend(handles=[Line2D([], [], marker="o", color=MUTED, markerfacecolor="white", markeredgecolor=MUTED, markersize=5, linewidth=1.2, label="Published"),
                       Line2D([], [], marker="o", color="#2a78d6", markerfacecolor="#2a78d6", markersize=5, linewidth=1.2, label="Forge")],
              frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(0.3, 1.0), fontsize=7.6, columnspacing=0.9, handletextpad=0.3)
    dd.set_title("(d) Estimated effects", fontsize=9, fontweight="bold", loc="left", pad=30, x=-0.62)
    save(fig, "fig_case")
    SRC.append("| `fig_case` | `carc_results/main/lazega_partners/forge3/rep1/trajectory.jsonl`; `figures/data/lazega_partners_network.json`, `lazega_partners_layout.json`, `lazega_run1_gof_sim.json` (written by `scripts/lazega_gof_sim.R`), `lazega_run1_final_eval.json` (rows of `analysis/reeval_long_s1/s2.jsonl` and `reeval_long_refs_s1/s2.jsonl`) | 12 lines; whole files | (a) observed network; (b) BIC of each fitted model, first Forge run; (c) observed and simulated distributions (500 networks from the reported model); (d) estimates of the published specification and of the reported model, final evaluation, seed set 1 |")
    return bic, kept, pv


if __name__ == "__main__":
    d = json.loads((T.A / "figures" / "anytime_curves.json").read_text())
    fig_efficiency(d)
    fig_networks()
    print(fig_roles(d))
    bic, kept, pv = fig_case()
    (FIG / "SOURCES.md").write_text("# Sources of the data figures\n\nPaths are relative to `experiments/ans_2026_11/` unless they start with `figures/`. Drawn by `scripts/make_figures.py`.\n\n"
                                    "| figure | source file | part | content |\n|---|---|---|---|\n" + "\n".join(SRC) + "\n")
    print("\n".join(SRC))
    print([round(q, 1) for q in bic], kept, pv)
