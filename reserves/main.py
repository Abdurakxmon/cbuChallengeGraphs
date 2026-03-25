import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

dates = pd.date_range('2024-01-01', periods=22, freq='MS')

gold = [
    24632.2, 24925.9, 24096.8, 25374.5, 26533.6, 26812.4,
    27318.9, 29156.7, 30397.1, 31860.3, 33364.1, 32741.1,
    32036.7, 35062.8, 36000.0, 36880.0, 37652.6, 37654.8,
    38417.8, 38682.8, 40065.9, 44236.4
]
fx = [
    9369.5,  7931.1,  7549.6,  8260.3,  8021.7,  9266.6,
    8469.8,  7688.2,  8191.3,  8709.6,  9220.4,  8183.7,
    8597.7,  7298.5,  9533.2, 10416.2, 11033.1, 11445.0,
    9559.5,  9496.2,  9447.0, 10182.7
]
total = [g + f for g, f in zip(gold, fx)]

CBU_BLUE  = '#003087'
CBU_GOLD  = '#D4AC0D'
CBU_TEAL  = '#007A4D'
CBU_GRAY  = '#6D6E71'
CBU_LGRAY = '#CCCCCC'
IMF_CYAN  = '#009EDB'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'figure.facecolor': 'white',
    'axes.facecolor':   'white',
})

fig, ax = plt.subplots(figsize=(11, 6.2), dpi=150)
plt.subplots_adjust(left=0.08, right=0.88, top=0.80, bottom=0.14)

# ── LINES ────────────────────────────────────────────────────────────────────
ax.plot(dates, gold,  '-o', lw=2.2, color=CBU_GOLD, ms=5,
        markerfacecolor=CBU_GOLD,  markeredgewidth=0, zorder=4, label='Oltin rezervi')
ax.plot(dates, fx,    '-s', lw=2.2, color=CBU_TEAL,  ms=5,
        markerfacecolor=CBU_TEAL,  markeredgewidth=0, zorder=4, label='Chet el valyutasi')
ax.plot(dates, total, '-^', lw=2.5, color=CBU_BLUE,  ms=5,
        markerfacecolor=CBU_BLUE,  markeredgewidth=0, zorder=5, label='Jami rezervlar')

# ── YEAR DIVIDER ─────────────────────────────────────────────────────────────
ax.axvline(pd.Timestamp('2025-01-01'), color=CBU_LGRAY, lw=0.9, ls='--', zorder=2)
ax.text(pd.Timestamp('2025-01-01'), 57500, '  2025',
        fontsize=9, color=CBU_GRAY, va='top', fontweight='bold')
ax.text(pd.Timestamp('2025-01-01'), 57500, '2024  ',
        fontsize=9, color=CBU_GRAY, va='top', ha='right', fontweight='bold')

# ── END-OF-LINE LABELS (right side) ──────────────────────────────────────────
end_series = [(total, CBU_BLUE), (gold, CBU_GOLD), (fx, CBU_TEAL)]
end_raw = [s[-1] for s, _ in end_series]

def nudge(raw, gap=900):
    nd = list(raw)
    for _ in range(30):
        for i in range(1, len(nd)):
            if nd[i] - nd[i-1] < gap:
                nd[i] = nd[i-1] + gap
    return nd

sorted_pairs = sorted(zip(end_raw, range(len(end_raw))))
raw_sorted = [v for v, _ in sorted_pairs]
nudged_sorted = nudge(raw_sorted)
nudge_map = {idx: nudged_sorted[k] for k, (_, idx) in enumerate(sorted_pairs)}

PAD = pd.Timedelta(days=4)
for i, (vals, color) in enumerate(end_series):
    ny = nudge_map[i]
    raw = vals[-1]
    if abs(ny - raw) > 200:
        ax.plot([dates[-1], dates[-1] + PAD], [raw, ny], color=color, lw=0.8)
    ax.text(dates[-1] + PAD + pd.Timedelta(days=2), ny,
            f'{raw/1000:.1f}',
            ha='left', va='center', fontsize=11, fontweight='bold', color=color)

# ── AXES ─────────────────────────────────────────────────────────────────────
ax.set_xlim(dates[0] - pd.Timedelta(days=10),
            dates[-1] + pd.Timedelta(days=8))
ax.set_ylim(0, 60000)
ax.yaxis.set_major_locator(mticker.MultipleLocator(5000))
ax.yaxis.set_major_formatter(
    mticker.FuncFormatter(lambda v, _: f'{v/1000:.0f}' if v > 0 else '0'))
ax.set_ylabel('USD mlrd.', fontsize=10, color='#333', labelpad=6)
ax.tick_params(axis='y', labelsize=9, length=0, colors='#555')
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax.tick_params(axis='x', labelsize=8.5, length=3, color=CBU_LGRAY)

ax.spines['bottom'].set_visible(True)
ax.spines['bottom'].set_color('#888888')
ax.spines['bottom'].set_linewidth(0.9)
ax.spines['left'].set_visible(True)
ax.spines['left'].set_color('#888888')
ax.spines['left'].set_linewidth(0.9)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# ── TITLE ────────────────────────────────────────────────────────────────────
ax.set_title(
    "Xalqaro rezervlar: Oltin va Chet el valyutasi  |  2024 – 2025",
    loc='left', fontsize=11.5, fontweight='bold', color='#111', pad=10)

ax.text(0.002, 0.998,
        "↑  Rezervdagi o'sish  |  ↓  Intervensiya",
        transform=ax.transAxes, fontsize=8, color=CBU_GRAY,
        ha='left', va='top', style='italic')

# ── LEGEND ───────────────────────────────────────────────────────────────────
leg = ax.legend(loc='upper left', bbox_to_anchor=(0.002, 0.91), ncol=1,
    fontsize=9, frameon=True, edgecolor='#BBBBBB', fancybox=False,
    handlelength=2.2, handletextpad=0.6, borderpad=0.6)
leg.get_frame().set_linewidth(0.7)

fig.text(0.08, 0.01,
    "Manba: O'zbekiston Respublikasi Markaziy banki  |  Et Alia jamoasi  |  CBU Challenge 2026",
    fontsize=7.8, color='#777', va='bottom')

out = 'uzbekistan_reserves_uz.png'
fig.savefig(out, dpi=150, facecolor='white', bbox_inches='tight')
print(f'Saved: {out}')