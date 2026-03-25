import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.patches as mpatches
import numpy as np

panels = [
    ("Kredit/Depozit\nnisbati (%)", 189,  98,  "%"),
    ("Kreditlar\n(mlrd. so'm)",    408858, 201522, "mlrd"),
    ("Depozitlar\n(mlrd. so'm)",   216179, 203843, "mlrd"),
]

C_DAVLAT = '#1A3A6B'
C_BOSHQA = '#5B8DB8'
CBU_BLUE = '#003087'
IMF_CYAN = '#009EDB'

plt.rcParams.update({'font.family':'DejaVu Sans',
                     'figure.facecolor':'white','axes.facecolor':'white'})

fig, axes = plt.subplots(1, 3, figsize=(11, 6.2), dpi=150)
plt.subplots_adjust(left=0.09, right=0.97, top=0.82, bottom=0.22, wspace=0.42)

BAR_W = 0.45
xlabels = ["Davlat ulushi\nmavjud banklar", "Boshqa\nbanklar"]

for i, (ax, (title, v_davlat, v_boshqa, fmt)) in enumerate(zip(axes, panels)):
    is_pct = fmt == "%"
    scale  = 1 if is_pct else 1000
    d = v_davlat / scale
    b = v_boshqa / scale

    ax.bar(0, d, BAR_W, color=C_DAVLAT, zorder=3)
    ax.bar(1, b, BAR_W, color=C_BOSHQA, zorder=3)

    lbl_d = f"{int(d)}%" if is_pct else f"{int(d)}"
    lbl_b = f"{int(b)}%" if is_pct else f"{int(b)}"
    ax.text(0, d + max(d,b)*0.02, lbl_d,
            ha='center', va='bottom', fontsize=12, fontweight='bold', color=C_DAVLAT)
    ax.text(1, b + max(d,b)*0.02, lbl_b,
            ha='center', va='bottom', fontsize=12, fontweight='bold', color=C_BOSHQA)

    ax.set_xlim(-0.6, 1.6)
    ax.set_ylim(0, max(d,b) * 1.45)

    # if is_pct:
    #     ax.yaxis.set_major_locator(mticker.MultipleLocator(50))
    #     ax.yaxis.set_major_formatter(mticker.FuncFormatter(
    #         lambda v,_: f"{int(v)}%" if v>0 else "0"))
    # else:
    #     ax.yaxis.set_major_locator(mticker.MultipleLocator(100))
    #     ax.yaxis.set_major_formatter(mticker.FuncFormatter(
    #         lambda v,_: f"{int(v)}" if v>0 else "0"))

    # y-axis: only show on leftmost panel
    # if i == 0:
    #     ax.tick_params(axis='y', labelsize=8.5, length=0, colors='#555')
    #     ax.spines['left'].set_color('#888')
    #     ax.spines['left'].set_linewidth(0.9)
    # else:
    ax.tick_params(axis='y', length=0, labelsize=0)
    ax.yaxis.set_ticklabels([])
    ax.spines['left'].set_visible(False)

    # x-axis labels — same on every panel
    ax.set_xticks([0, 1])
    ax.set_xticklabels(xlabels, fontsize=9, fontweight='bold',
                       color='#111', multialignment='center')
    ax.tick_params(axis='x', length=3, color='#888', pad=4)

    # color the tick labels individually
    ax.get_xticklabels()[0].set_color(C_DAVLAT)
    ax.get_xticklabels()[1].set_color(C_BOSHQA)

    ax.spines['bottom'].set_color('#888')
    ax.spines['bottom'].set_linewidth(0.9)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    ax.set_title(title, fontsize=10.5, fontweight='bold', color='#111', pad=1)


fig.suptitle("Bank turlari bo'yicha kredit va depozitlar taqqoslama",
             x=0.5, fontsize=12, fontweight='bold', color='#111', y=0.96)
fig.text(0.06, 0.01,
    "Manba: O'zbekiston Respublikasi Markaziy banki  |  Et Alia jamoasi  |  CBU Challenge 2026",
    fontsize=7.8, color='#777', va='bottom')

fig.savefig('bank_comparison_uz.png', dpi=150,
            facecolor='white', bbox_inches='tight')
print('Saved')
