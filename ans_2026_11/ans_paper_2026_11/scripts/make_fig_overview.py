"""Draw the compact conceptual overview from the observed Lazega partners network.

Usage: python3 scripts/make_fig_overview.py
The observed network and its existing layout are shared with the case figure.
"""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

FIG = Path(__file__).resolve().parent.parent / 'figures'
net = json.loads((FIG / 'data/lazega_partners_network.json').read_text())
layout = json.loads((FIG / 'data/lazega_partners_layout.json').read_text())
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8, 'pdf.fonttype': 42})
INK, MUTED, LINE = '#1f2933', '#6b7785', '#c9d1d9'
LLM, LLM_BG, STAT, STAT_BG, PANEL = '#2f6fba', '#eaf2fb', '#2e7d4f', '#e8f5ec', '#f4f5f7'
OFFICE = {'1': '#4c6ef5', '2': '#f08c00', '3': '#12b886'}
W, H = 7.4, 3.6
fig = plt.figure(figsize=(W, H))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis('off')


def box(x, y, w, h, fc, ec=LINE, lw=0.7, r=0.06):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw))


def txt(x, y, text, size=7.8, color=INK, weight='normal', ha='left', va='top', ls=1.15):
    ax.text(x, y, text, fontsize=size, color=color, weight=weight, ha=ha, va=va, linespacing=ls)


def arrow(x0, y0, x1, y1, lw=1.3, ms=7):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=ms, color=MUTED, lw=lw, shrinkA=0, shrinkB=0))


def header(x, number, title):
    ax.add_patch(plt.Circle((x + 0.16, H - 0.20), 0.085, color=INK))
    txt(x + 0.16, H - 0.20, number, 7.2, 'white', 'bold', ha='center', va='center')
    txt(x + 0.31, H - 0.10, title, 10.0, weight='bold')


x1, w1 = 0.05, 2.15
x2, w2 = 2.38, 2.42
x3, w3 = 4.98, 2.37
for x, w, number, title in [(x1, w1, '1', 'Input'), (x2, w2, '2', 'Forge'), (x3, w3, '3', 'Output')]:
    box(x, 0.28, w, H - 0.33, PANEL)
    header(x, number, title)

# Preserve every observed partner and tie, in the original network layout.
txt(x1 + 0.12, 3.14, 'Observed network', 8.5, weight='bold')
txt(x1 + 0.12, 2.94, f"{len(net['nodes'])} law-firm partners\n{len(net['edges'])} collaboration ties", 7.8, MUTED)
pos = {int(k): (x1 + 0.16 + p[0] * 1.83, 1.48 + p[1] * 1.14) for k, p in layout['positions'].items()}
for i, n in enumerate(layout['isolates']):
    pos[n] = (x1 + 1.94 - i * 0.13, 1.39)
for u, v in net['edges']:
    ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color='#a3adb8', lw=0.45, zorder=1)
for n, node in enumerate(net['nodes'], 1):
    ax.scatter(*pos[n], s=22, marker='o' if node['Practice'] == '1' else 's', color=OFFICE[node['Office']], edgecolor='white', linewidth=0.5, zorder=2)
for i, k in enumerate('123'):
    xx = x1 + 0.17 + i * 0.65
    ax.scatter(xx, 1.25, s=16, color=OFFICE[k])
    txt(xx + 0.07, 1.25, f'Office {k}', 6.6, MUTED, va='center')
for i, marker in enumerate(['o', 's']):
    xx = x1 + 0.17 + i * 0.89
    ax.scatter(xx, 1.09, s=16, marker=marker, color=MUTED)
    txt(xx + 0.07, 1.09, f'Practice {i + 1}', 6.6, MUTED, va='center')
box(x1 + 0.10, 0.37, w1 - 0.20, 0.63, 'white')
txt(x1 + 0.20, 0.93, 'Domain description', 8.0, weight='bold')
txt(x1 + 0.20, 0.75, 'Professional collaboration among\npartners in different offices\nand practice areas.', 7.6)

# Each stage states its purpose; Figure 2 supplies the technical mechanics.
stages = [
    (2.53, 'Propose', 'Suggest hypotheses from network\ninformation and domain knowledge.', LLM, LLM_BG),
    (1.82, 'Evaluate', 'Fit and assess ERGMs using\nfixed statistical rules.', STAT, STAT_BG),
    (1.11, 'Refine', 'Revise hypotheses using\nstatistical feedback.', LLM, LLM_BG),
    (0.40, 'Interpret', 'Explain estimated effects in\nthe research setting.', LLM, LLM_BG),
]
for i, (y, title, body, color, bg) in enumerate(stages):
    box(x2 + 0.10, y, w2 - 0.20, 0.61, bg, ec=color, lw=0.7)
    txt(x2 + 0.20, y + 0.53, title, 8.8, color, 'bold')
    txt(x2 + 0.20, y + 0.33, body, 7.8)
    if i < len(stages) - 1:
        arrow(x2 + w2 / 2, y - 0.01, x2 + w2 / 2, stages[i + 1][0] + 0.62, lw=0.8, ms=5)

box(x3 + 0.10, 1.38, w3 - 0.20, 1.76, 'white')
txt(x3 + 0.20, 3.03, 'Selected model', 8.8, weight='bold')
for i, effect in enumerate(['Common collaborators', 'Same office', 'Same practice']):
    yy = 2.78 - 0.20 * i
    txt(x3 + 0.20, yy, '✓', 8.2, STAT)
    txt(x3 + 0.38, yy, effect, 8.0)
box(x3 + 0.18, 1.49, w3 - 0.36, 0.69, STAT_BG, ec=STAT_BG)
txt(x3 + 0.28, 2.09, 'Additional effect', 7.8, STAT, 'bold')
txt(x3 + 0.28, 1.90, "Differences between offices in\npartners' overall tendency\nto collaborate.", 7.8)
box(x3 + 0.10, 0.40, w3 - 0.20, 0.86, 'white')
txt(x3 + 0.20, 1.16, 'Scientific insight', 8.8, weight='bold')
txt(x3 + 0.20, 0.94, "Office membership is associated\nwith both partners' tendency to\ncollaborate and their preference\nfor same-office colleagues.", 7.7)

arrow(x1 + w1 + 0.025, 1.95, x2 - 0.025, 1.95)
arrow(x2 + w2 + 0.025, 1.95, x3 - 0.025, 1.95)
for x, color, label in [(1.70, LLM, 'Language-model guidance'), (4.10, STAT, 'Statistical evaluation')]:
    ax.scatter(x, 0.12, s=22, color=color)
    txt(x + 0.10, 0.12, label, 7.4, MUTED, va='center')
fig.savefig(FIG / 'fig_overview.pdf')
fig.savefig(FIG / 'fig_overview.png', dpi=220)
plt.close(fig)
print(f"Overview: {len(net['nodes'])} partners, {len(net['edges'])} observed ties; {W} × {H} inches")
