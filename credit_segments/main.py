import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as mpatches
import matplotlib.dates as mdates
from matplotlib.lines import Line2D
import pandas as pd
import numpy as np
import openpyxl

path = "loan_portfolio_time_series.xlsx"
wb = openpyxl.load_workbook(path, data_only=True)
ws_chart = wb["Chart 1 – YoY Growth"]
ws_raw = wb["Loan Portfolio Time Series"]

dates = pd.to_datetime([ws_chart.cell(4, c).value for c in range(2, 14)])
total_yoy = np.array([ws_chart.cell(5, c).value for c in range(2, 14)], dtype=float) * 100
indiv_yoy = np.array([ws_chart.cell(6, c).value for c in range(2, 14)], dtype=float) * 100
legal_yoy = np.array([ws_chart.cell(8, c).value for c in range(2, 14)], dtype=float) * 100

headers = pd.to_datetime(
    [ws_raw.cell(3, c).value for c in range(2, ws_raw.max_column + 1)],
    errors="coerce"
)

date_to_col = {
    d.strftime("%Y-%m"): c
    for c, d in zip(range(2, ws_raw.max_column + 1), headers)
    if pd.notna(d)
}

def read_row_vals(row_num, dates_subset):
    vals = []
    for d in dates_subset:
        key = d.strftime("%Y-%m")
        c = date_to_col.get(key)
        if c is None:
            raise KeyError(f"Month {key} not found in raw sheet headers")
        v = ws_raw.cell(row_num, c).value
        vals.append(np.nan if v in (None, "-") else float(v))
    return np.array(vals, dtype=float)

total_amt = read_row_vals(4, dates)
indiv_amt = read_row_vals(5, dates)
mort_amt  = read_row_vals(6, dates)
legal_amt = read_row_vals(15, dates)

indiv_share = indiv_amt / total_amt * 100
legal_share = legal_amt / total_amt * 100
mort_share  = mort_amt / total_amt * 100

ORANGE = "#C0522A"
BLUE   = "#2563A8"
GRAY   = "#999999"
TEAL   = "#6F8F8D"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

fig, ax = plt.subplots(figsize=(13, 7.2), dpi=160)
plt.subplots_adjust(left=0.07, right=0.92, top=0.87, bottom=0.15)

ax2 = ax.twinx()
x = mdates.date2num(dates)
bar_w = 7

ax2.bar(x - bar_w, indiv_share, width=bar_w * 0.9, alpha=0.24, color=ORANGE, zorder=1)
ax2.bar(x,         legal_share, width=bar_w * 0.9, alpha=0.18, color=BLUE,   zorder=1)
ax2.bar(x + bar_w, mort_share,  width=bar_w * 0.9, alpha=0.28, color=TEAL,   zorder=1)

ax.plot(dates, indiv_yoy, "-o", lw=2.8, color=ORANGE, ms=5.6,
        markerfacecolor=ORANGE, markeredgewidth=0, zorder=5)
ax.plot(dates, legal_yoy, "-o", lw=2.8, color=BLUE, ms=5.6,
        markerfacecolor=BLUE, markeredgewidth=0, zorder=5)
ax.plot(dates, total_yoy, "--", lw=1.9, color=GRAY, zorder=4)

label_x = dates[-1] + pd.Timedelta(days=6)
ax.text(label_x, indiv_yoy[-1], f"{indiv_yoy[-1]:.1f}%", fontsize=11,
        fontweight="bold", color=ORANGE, va="center", ha="left")
ax.text(label_x, total_yoy[-1], f"{total_yoy[-1]:.1f}%", fontsize=11,
        fontweight="bold", color=GRAY, va="center", ha="left")
ax.text(label_x, legal_yoy[-1], f"{legal_yoy[-1]:.1f}%", fontsize=11,
        fontweight="bold", color=BLUE, va="center", ha="left")

share_note = (
    f"Portfolio shares:\n"
    f"Individuals  {indiv_share[-1]:.1f}%\n"
    f"Legal entities  {legal_share[-1]:.1f}%\n"
    f"Mortgage  {mort_share[-1]:.1f}%"
)
ax2.text(1.005, 0.83, share_note, transform=ax2.transAxes,
         fontsize=9.2, color="#444444", va="top", ha="left",
         bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#DDDDDD"))

ax.set_xlim(dates[0] - pd.Timedelta(days=12), dates[-1] + pd.Timedelta(days=34))
ax.set_ylim(0, 32)
ax.yaxis.set_major_locator(mticker.MultipleLocator(5))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax.tick_params(axis="y", labelsize=9, length=0, colors="#555")

ax2.set_ylim(0, 80)
ax2.yaxis.set_major_locator(mticker.MultipleLocator(10))
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax2.tick_params(axis="y", labelsize=9, length=0, colors="#666666")

ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
ax.tick_params(axis="x", labelsize=8.5, length=3, color="#888888")

for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
ax.spines["bottom"].set_color("#888888")
ax.spines["bottom"].set_linewidth(0.9)
ax.spines["left"].set_color("#888888")
ax.spines["left"].set_linewidth(0.9)

ax2.spines["top"].set_visible(False)
ax2.spines["left"].set_visible(False)
ax2.spines["right"].set_color("#BBBBBB")
ax2.spines["right"].set_linewidth(0.9)


legend_items = [
    Line2D([0], [0], color=ORANGE, lw=2.8, marker="o", markersize=5.6,
           label="Individuals loan growth (YoY)"),
    Line2D([0], [0], color=BLUE, lw=2.8, marker="o", markersize=5.6,
           label="Legal entities loan growth (YoY)"),
    Line2D([0], [0], color=GRAY, lw=1.9, ls="--", label="Total loan growth (YoY)"),
    mpatches.Patch(color=ORANGE, alpha=0.24, label="Individuals share"),
    mpatches.Patch(color=BLUE, alpha=0.18, label="Legal entities share"),
    mpatches.Patch(color=TEAL, alpha=0.28, label="Mortgage share"),
]
ax.legend(handles=legend_items, loc="upper left", ncol=2, fontsize=9,
          frameon=False, handlelength=2.0, handletextpad=0.6, columnspacing=1.2)

ax.set_title("Uzbekistan loan growth and portfolio shares | Feb 2025 – Feb 2026",
             loc="left", fontsize=12, fontweight="bold", color="#111111", pad=10)
fig.text(0.07, 0.04,
         "Source: Central Bank of Uzbekistan | Shares are portfolio shares of total loans | Mortgage is a subset of individual loans",
         fontsize=8, color="#777777", va="bottom")

fig.savefig("uzbekistan_credit_growth_and_shares_en.png", dpi=160, facecolor="white", bbox_inches="tight")
print("Saved: uzbekistan_credit_growth_and_shares_en.png")