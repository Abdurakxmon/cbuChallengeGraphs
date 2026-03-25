import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as mpatches
import pandas as pd
import numpy as np

quarters = ['Q1\n2024','Q2\n2024','Q3\n2024','Q4\n2024',
            'Q1\n2025','Q2\n2025','Q3\n2025','Q4\n2025']
x = np.arange(len(quarters))

china  = [5.3, 4.7, 4.6, 5.4, 5.4, 5.2, 4.8, 4.5]
russia = [5.4, 4.1, 3.1, 3.8, 3.5, 1.1, 0.6, 0.6]
kazakh = [4.2, 3.8, 4.9, 5.8, 5.6, 6.2, 6.3, 6.5]
turkey = [5.7, 3.0, 2.1, 3.0, 2.3, 4.7, 3.8, 3.4]
usa    = [1.6, 3.0, 3.1, 2.4, 3.6, 3.8, 4.4, 0.7]

labels = ["Xitoy", "Rossiya", "Qozogiston", "Turkiya", "AQSH"]
colors = ['#C0522A', '#2563A8', '#007A4D', '#9B59B6', '#888888']
data   = [china, russia, kazakh, turkey, usa]

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'figure.facecolor': 'white',
    'axes.facecolor':   'white',
})

fig, ax = plt.subplots(figsize=(11, 6.2), dpi=150)
plt.subplots_adjust(left=0.07, right=0.86, top=0.88, bottom=0.14)

ax.axvline(3.5, color='#CCCCCC', lw=1.0, ls='--', zorder=2)
ax.text(3.5, 7.1, '  2025', fontsize=9, color='#888', va='top', ha='left', fontweight='bold')
ax.text(3.5, 7.1, '2024  ', fontsize=9, color='#888', va='top', ha='right', fontweight='bold')

for label, color, vals in zip(labels, colors, data):
    ax.plot(x, vals, '-o', lw=2.4, color=color,
            ms=5.5, markerfacecolor=color, markeredgewidth=0, zorder=5, label=label)

# end labels with simple nudge
end_raw = [(d[-1], i) for i, d in enumerate(data)]
end_raw.sort()
positions = [v for v, _ in end_raw]
for k in range(30):
    for i in range(1, len(positions)):
        if positions[i] - positions[i-1] < 0.25:
            positions[i] = positions[i-1] + 0.25

nudged_map = {idx: positions[k] for k, (_, idx) in enumerate(end_raw)}

for i, (label, color, vals) in enumerate(zip(labels, colors, data)):
    ny = nudged_map[i]
    if abs(ny - vals[-1]) > 0.05:
        ax.plot([x[-1], x[-1]+0.18], [vals[-1], ny], color=color, lw=0.8, zorder=4)
    ax.text(x[-1] + 0.25, ny, f'{vals[-1]:.1f}%',
            fontsize=10, fontweight='bold', color=color, va='center', ha='left')

ax.set_xlim(-0.5, len(quarters) + 1.5)
ax.set_ylim(-0.3, 7.5)
ax.yaxis.set_major_locator(mticker.MultipleLocator(1))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda v, _: f'{v:.0f}%' if v >= 0 else ''))
ax.tick_params(axis='y', labelsize=9, length=0, colors='#555')
ax.set_xticks(x)
ax.set_xticklabels(quarters, fontsize=8.5)
ax.tick_params(axis='x', labelsize=8.5, length=3, color='#888888')

ax.spines['bottom'].set_visible(True)
ax.spines['bottom'].set_color('#888888')
ax.spines['bottom'].set_linewidth(0.9)
ax.spines['left'].set_visible(True)
ax.spines['left'].set_color('#888888')
ax.spines['left'].set_linewidth(0.9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

ax.legend(loc='upper left', fontsize=9, frameon=False,
          handlelength=1.8, handletextpad=0.5, labelcolor='#444444',
          ncol=5, bbox_to_anchor=(0.0, 1.0))

ax.set_title("Hamkor mamlakatlar YaIM o'sishi (YoY %, choraklik)  |  2024–2025",
             loc='left', fontsize=11.5, fontweight='bold', color='#111', pad=10)
fig.text(0.07, 0.02,
    "Manba: Milliy statistika idoralari, IMF  |  Et Alia jamoasi  |  CBU Challenge 2026",
    fontsize=7.8, color='#777', va='bottom')

out = 'partner_gdp_growth_uz.png'
fig.savefig(out, dpi=150, facecolor='white', bbox_inches='tight')
print(f'Saved: {out}')