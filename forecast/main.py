import openpyxl
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from datetime import datetime

# =========================
# CONFIG
# =========================
FILE_PATH = "forecasts.xlsx"   # change if needed
SHEET_NAME = "endo"
OUTPUT_FILE = "forecast_uz.png"

# Scenario labels and workbook suffix mapping
SCENARIOS = {
    "Bazaviy prognoz": "B",
    "Subsidiya qisqarishi shoki": "SUB",
    "Neft shoki": "WAR",
    "Oltin shoki": "G",
}

# Line colors to match your sample
COLORS = {
    "Bazaviy prognoz": "blue",
    "Subsidiya qisqarishi shoki": "red",
    "Neft shoki": "#6b4f3a",   # brown
    "Oltin shoki": "gold",
}

# =========================
# HELPERS
# =========================
def parse_period(period_str: str) -> datetime:
    # Converts "2026M02" -> datetime(2026, 2, 1)
    year = int(period_str[:4])
    month = int(period_str[-2:])
    return datetime(year, month, 1)

def hit_5_rounded(series, periods):
    """
    Returns the first period where value rounded to 1 decimal is <= 5.0
    so values like 5.04 also count as 5.0.
    """
    for p, v in zip(periods, series):
        if v is None:
            continue
        if round(v, 1) <= 5.0:
            return p, v
    return None, None

# =========================
# LOAD DATA
# =========================
wb = openpyxl.load_workbook(FILE_PATH, data_only=True)
ws = wb[SHEET_NAME]

# Read header row
headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
col_map = {h: i + 1 for i, h in enumerate(headers) if h is not None}

# Read periods from column A
periods_raw = []
for r in range(2, ws.max_row + 1):
    val = ws.cell(r, 1).value
    if val:
        periods_raw.append(val)

periods = [parse_period(p) for p in periods_raw]

def read_series(base_name, suffix):
    col_name = f"{base_name}_{suffix}"
    col_idx = col_map[col_name]
    values = []
    for r in range(2, 2 + len(periods_raw)):
        values.append(ws.cell(r, col_idx).value)
    return values

data = {
    "Inflatsiya": {name: read_series("INFLATION", suf) for name, suf in SCENARIOS.items()},
    "YaIM": {name: read_series("DEMAND", suf) for name, suf in SCENARIOS.items()},
    "Foiz stavkasi": {name: read_series("RATE", suf) for name, suf in SCENARIOS.items()},
    "Valyuta kursi": {name: read_series("EXCHANGERATE", suf) for name, suf in SCENARIOS.items()},
}

# =========================
# PLOT
# =========================
fig, axes = plt.subplots(2, 2, figsize=(16, 10))
fig.patch.set_facecolor("white")

# ---- 1. Inflation ----
ax = axes[0, 0]
for scenario, series in data["Inflatsiya"].items():
    print(scenario)
    sub = "Subsidiya qisqarishi shoki"
    war = "Neft shoki"

    ax.plot(periods, series, linewidth=2.5, color=COLORS[scenario], label=scenario)

    # Mark first time rounded value reaches 5.0
    hit_date, hit_value = hit_5_rounded(series, periods)
    if hit_date is not None:
        ax.scatter(hit_date, hit_value, color=COLORS[scenario], s=45, zorder=5)
        ax.annotate(
            hit_date.strftime("%b"),
            xy=(hit_date, hit_value),
            xytext=((0 if scenario==sub else -5), -12 if(scenario==sub or scenario==war) else 10),
            textcoords="offset points",
            fontsize=9,
            color=COLORS[scenario]
        )

ax.set_title("Inflatsiya prognozlari", fontsize=14, weight="bold")
ax.set_ylabel("Foiz (%)")
ax.set_ylim(4.0, 9.0)
ax.axhline(5.0, color="black", linestyle="--", linewidth=1)
ax.text(periods[-1], 5.03, "5.0%", ha="right", va="bottom", fontsize=9, color="black")

# ---- 2. GDP / Demand ----
ax = axes[0, 1]
for scenario, series in data["YaIM"].items():
    ax.plot(periods, series, linewidth=2.5, color=COLORS[scenario], label=scenario)

ax.set_title("YaIMning siklik komponenti prognozlari", fontsize=14, weight="bold")
ax.set_ylabel("Mlrd so'm")   # change unit if your managers use another one
ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x:,.0f}"))

# ---- 3. Interest Rate ----
ax = axes[1, 0]
for scenario, series in data["Foiz stavkasi"].items():
    ax.plot(periods, series, linewidth=2.5, color=COLORS[scenario], label=scenario)

ax.set_title("Foiz stavkasi prognozlari", fontsize=14, weight="bold")
ax.set_ylabel("Foiz (%)")

# ---- 4. Exchange Rate ----
ax = axes[1, 1]
for scenario, series in data["Valyuta kursi"].items():
    ax.plot(periods, series, linewidth=2.5, color=COLORS[scenario], label=scenario)

ax.set_title("Valyuta kursidagi logarifmik o'zgarish prognozlari", fontsize=14, weight="bold")
ax.set_ylabel("Log o'zgarish")
ax.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x:.2f}"))

# =========================
# COMMON AXIS FORMATTING
# =========================
for ax in axes.flat:
    ax.set_xlim(periods[0], periods[-1])
    ax.set_xlabel("")
    ax.grid(True, alpha=0.35)

    # Show year labels
    year_ticks = []
    seen = set()
    for d in periods:
        if d.year not in seen:
            year_ticks.append(d)
            seen.add(d.year)
    ax.set_xticks(year_ticks)
    ax.set_xticklabels([d.strftime("%Y") for d in year_ticks], fontsize=10)

# Legend across bottom
handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(
    handles,
    labels,
    loc="lower center",
    ncol=4,
    frameon=True,
    fontsize=11,
    bbox_to_anchor=(0.5, 0.02)
)

plt.subplots_adjust(hspace=0.28, wspace=0.20, bottom=0.14)
plt.savefig(OUTPUT_FILE, dpi=200, bbox_inches="tight")
# plt.show()