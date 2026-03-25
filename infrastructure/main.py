import matplotlib.pyplot as plt
import numpy as np

# Data
years = ['2023', '2024', '2025']
gdp = [1070000, 1454392, 1849650]
budget_exp = [343212, 427640, 480496]
OUTPUT_FILE = "infra_classic_white_uz.png"

# Softer, management-friendly palette
BAR_COLOR = "#003087"
LINE_COLOR = "#BFA46F"
GRID = "#E6EAF0"
TEXT = "#374151"
SPINE = "#C9D2DC"
BG = "#FFFFFF"

# Calculate ratio
ratio = [(b / y) * 100 for b, y in zip(budget_exp, gdp)]

# Plot
fig, ax = plt.subplots(figsize=(9, 5), facecolor=BG)
ax.set_facecolor(BG)

bars = ax.bar(
    years,
    ratio,
    width=0.48,
    color=BAR_COLOR,
    edgecolor=BAR_COLOR,
    linewidth=0.8,
    zorder=2
)

# Subtle line to emphasize decline
ax.plot(
    years,
    ratio,
    color=LINE_COLOR,
    linewidth=1.8,
    marker='o',
    markersize=5,
    markerfacecolor=LINE_COLOR,
    markeredgecolor=LINE_COLOR,
    zorder=3
)

# Value labels
for bar, val in zip(bars, ratio):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.25,
        f"{val:.2f}%",
        ha='center',
        va='bottom',
        fontsize=10.5,
        color=TEXT,
        fontweight='semibold'
    )

# Titles and labels
ax.set_title(
    "Budjet xarajatlarining YaIMdagi ulushi",
    fontsize=14,
    fontweight='semibold',
    color=TEXT,
    pad=14
)
ax.set_ylabel("Foiz (%)", fontsize=11, color=TEXT)
ax.set_ylim(0, 36)

# Ticks
ax.tick_params(axis='x', colors=TEXT, labelsize=11)
ax.tick_params(axis='y', colors=TEXT, labelsize=10)

# Grid
ax.grid(axis='y', linestyle='-', linewidth=0.8, alpha=1, color=GRID)
ax.set_axisbelow(True)

# Clean spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color(SPINE)
ax.spines['bottom'].set_color(SPINE)

plt.savefig(OUTPUT_FILE, dpi=220, bbox_inches="tight", facecolor=fig.get_facecolor())

# plt.show()