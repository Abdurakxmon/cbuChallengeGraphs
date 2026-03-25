import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as mpatches
import pandas as pd
import numpy as np

# ── DATA ─────────────────────────────────────────────────────────────────────
dates = pd.to_datetime([
    '2025-02-01','2025-03-01','2025-04-01','2025-06-01',
    '2025-07-01','2025-08-01','2025-09-01','2025-10-01',
    '2025-11-01','2025-12-01','2026-01-01','2026-02-01'
])
total   = [13.3,15.0,16.8,18.7,17.3,16.7,16.1,14.2,15.0,14.3,14.9,14.5]
indiv   = [21.0,21.9,22.4,26.4,24.1,25.3,25.3,25.0,26.0,25.7,25.6,25.0]
legal   = [ 9.7,11.8,14.2,15.1,14.1,12.5,11.6, 9.0, 9.6, 8.6, 9.5, 9.2]

ORANGE  = '#C0522A'
BLUE    = '#2563A8'
LGRAY   = '#CCCCCC'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'figure.facecolor': 'white',
    'axes.facecolor':   'white',
})

fig, ax = plt.subplots(figsize=(11, 6.2), dpi=150)
plt.subplots_adjust(left=0.07, right=0.93, top=0.88, bottom=0.12)

# ── ORANGE FILL ───────────────────────────────────────────────────────────────
ax.fill_between(dates, indiv, alpha=0.13, color=ORANGE, zorder=1)

# ── GRID ─────────────────────────────────────────────────────────────────────
for y in [5, 10, 15, 20, 25, 30]:
    ax.axhline(y, color='#DDDDDD', lw=0.7, zorder=0)

# ── ~15% NOM GDP REFERENCE ───────────────────────────────────────────────────
ax.axhline(15, color='#888888', lw=1.3, linestyle='--', zorder=2)
ax.text(dates[0] - pd.Timedelta(days=2), 15.5,
        '~15% nom. GDP growth',
        fontsize=8.5, color='#666666', va='bottom', ha='left')

# ── LINES ─────────────────────────────────────────────────────────────────────
# Individuals — thick orange solid
ax.plot(dates, indiv, '-o', lw=2.6, color=ORANGE,
        ms=5.5, markerfacecolor=ORANGE, markeredgewidth=0, zorder=5)

# Legal — thick blue solid
ax.plot(dates, legal, '-o', lw=2.6, color=BLUE,
        ms=5.5, markerfacecolor=BLUE, markeredgewidth=0, zorder=5)

# Total — thin gray dashed
ax.plot(dates, total, '--', lw=1.6, color='#999999', zorder=4)

# ── END-OF-LINE LABELS ────────────────────────────────────────────────────────
ax.text(dates[-1] + pd.Timedelta(days=4), indiv[-1],
        f'{indiv[-1]:.1f}%',
        fontsize=11, fontweight='bold', color=ORANGE, va='center', ha='left')
ax.text(dates[-1] + pd.Timedelta(days=4), legal[-1],
        f'{legal[-1]:.1f}%',
        fontsize=11, fontweight='bold', color=BLUE, va='center', ha='left')

# ── ANNOTATION BOXES (matching reference style) ───────────────────────────────
# Orange box: "25%+ for 12 consecutive months"
# Count months where indiv >= 25
n_above = sum(1 for v in indiv if v >= 25)
ax.annotate(
    f'25%+ for {n_above} consecutive months',
    xy=(dates[5], indiv[5]),
    xytext=(dates[6], 28.2),
    fontsize=9.5, color=ORANGE, fontweight='bold',
    bbox=dict(boxstyle='round,pad=0.45', fc='white', ec=ORANGE, lw=1.4, alpha=0.95),
    arrowprops=dict(arrowstyle='->', color=ORANGE, lw=1.2,
                    connectionstyle='arc3,rad=-0.15'),
    zorder=8
)

# Blue box: "Slowing to single digits"
ax.annotate(
    'Slowing to single digits',
    xy=(dates[-1], legal[-1]),
    xytext=(dates[8], 5.5),
    fontsize=9.5, color=BLUE, fontweight='bold',
    bbox=dict(boxstyle='round,pad=0.45', fc='white', ec=BLUE, lw=1.4, alpha=0.95),
    arrowprops=dict(arrowstyle='->', color=BLUE, lw=1.2,
                    connectionstyle='arc3,rad=0.2'),
    zorder=8
)

# ── AXES ─────────────────────────────────────────────────────────────────────
ax.set_xlim(dates[0] - pd.Timedelta(days=10),
            dates[-1] + pd.Timedelta(days=30))
ax.set_ylim(0, 32)
ax.yaxis.set_major_locator(mticker.MultipleLocator(5))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda v, _: f'{v:.0f}%' if v > 0 else '0%'))
ax.tick_params(axis='y', labelsize=9, length=0, colors='#555')

# x-axis: month labels
import matplotlib.dates as mdates
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%Y'))
ax.tick_params(axis='x', labelsize=8.5, length=3, color=LGRAY)

for sp in ['top','right','bottom','left']:
    ax.spines[sp].set_visible(False)
ax.tick_params(axis='y', length=0)

# ── LEGEND ────────────────────────────────────────────────────────────────────
legend_items = [
    mpatches.Patch(color=ORANGE,    label='Loans to individuals'),
    mpatches.Patch(color=BLUE,      label='Loans to legal entities'),
    plt.Line2D([0],[0], color='#999999', lw=1.6, ls='--', label='Total loans (dashed)'),
]
ax.legend(handles=legend_items, loc='upper left', fontsize=9,
          frameon=False, handlelength=1.8, handletextpad=0.5,
          labelcolor='#444444')

# ── TITLE ─────────────────────────────────────────────────────────────────────
ax.set_title("Credit Growth by Segment (YoY %)  |  Feb 2025 – Feb 2026",
             loc='left', fontsize=11.5, fontweight='bold', color='#111', pad=10)

fig.text(0.07, 0.02,
    "Source: Central Bank of Uzbekistan  |  Et Alia team  |  CBU Challenge 2026",
    fontsize=7.8, color='#777', va='bottom')

out = '/mnt/user-data/outputs/uzbekistan_credit_segments.png'
fig.savefig(out, dpi=150, facecolor='white', bbox_inches='tight')
print(f'Saved: {out}')