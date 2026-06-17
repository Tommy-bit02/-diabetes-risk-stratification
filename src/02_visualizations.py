"""
=============================================================================
Standard American Diet & Diabetes Risk Stratification
VISUALIZATION PIPELINE — Publication-Grade Charts
=============================================================================
⚠️  RESEARCH PURPOSES ONLY: Educational and portfolio use only.
    Does not constitute medical advice. CDC BRFSS data, U.S. adults only.
=============================================================================
Run AFTER 01_data_pipeline.py
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# ── Style tokens ──────────────────────────────────────────────────────────────
PALETTE = {
    "bg":        "#0D1117",   # near-black canvas
    "panel":     "#161B22",   # card background
    "border":    "#30363D",   # subtle border
    "text":      "#E6EDF3",   # primary text
    "subtext":   "#8B949E",   # secondary text
    "green":     "#3FB950",   # low-risk / positive
    "yellow":    "#D29922",   # intermediate
    "red":       "#F85149",   # high-risk / negative
    "blue":      "#58A6FF",   # accent / model
    "purple":    "#BC8CFF",   # feature importance
}

FONT_TITLE  = {"fontsize": 17, "fontweight": "bold", "color": PALETTE["text"]}
FONT_LABEL  = {"fontsize": 11, "color": PALETTE["subtext"]}
FONT_TICK   = {"fontsize": 9,  "color": PALETTE["subtext"]}
DISCLAIMER  = "⚠️  Research purposes only · CDC BRFSS 2015 · U.S. adult population · Not medical advice"

def apply_dark_style(fig, ax_list):
    fig.patch.set_facecolor(PALETTE["bg"])
    for ax in ax_list if isinstance(ax_list, list) else [ax_list]:
        ax.set_facecolor(PALETTE["panel"])
        ax.tick_params(colors=PALETTE["subtext"], labelsize=9)
        for spine in ax.spines.values():
            spine.set_edgecolor(PALETTE["border"])
        ax.xaxis.label.set_color(PALETTE["subtext"])
        ax.yaxis.label.set_color(PALETTE["subtext"])
        ax.title.set_color(PALETTE["text"])

def add_disclaimer(fig):
    fig.text(0.5, 0.01, DISCLAIMER, ha='center', fontsize=7.5,
             color=PALETTE["subtext"], style='italic')


# =============================================================================
# CHART 1 — LIFESTYLE RISK GRADIENT (4-panel overview)
# =============================================================================

def chart_lifestyle_gradient():
    summary  = pd.read_csv("outputs/summary_stats.csv", index_col=0, header=0).squeeze()
    bmi_risk = pd.read_csv("outputs/bmi_risk_gradient.csv")
    lg       = pd.read_csv("outputs/lifestyle_gradient.csv")

    fig = plt.figure(figsize=(16, 10), facecolor=PALETTE["bg"])
    fig.suptitle(
        "Standard American Diet & Diabetes Risk Stratification",
        fontsize=21, fontweight="bold", color=PALETTE["text"], y=0.97
    )
    fig.text(0.5, 0.935,
             "How dietary patterns, BMI, and physical activity shift diabetes risk across the U.S. population",
             ha='center', fontsize=12, color=PALETTE["subtext"])

    gs = fig.add_gridspec(2, 3, hspace=0.45, wspace=0.35,
                          left=0.07, right=0.97, top=0.90, bottom=0.08)

    # ── Panel A: Population Donut ──────────────────────────────────────────
    ax_donut = fig.add_subplot(gs[0, 0])
    ax_donut.set_facecolor(PALETTE["panel"])

    pct_neg  = float(summary.loc['pct_negative_trend'])
    pct_pos  = float(summary.loc['pct_positive_trend'])
    pct_mix  = float(summary.loc['pct_mixed'])
    sizes    = [pct_neg, pct_mix, pct_pos]
    colors   = [PALETTE["red"], PALETTE["yellow"], PALETTE["green"]]
    wedges, _ = ax_donut.pie(
        sizes, colors=colors, startangle=90,
        wedgeprops=dict(width=0.48, edgecolor=PALETTE["bg"], linewidth=2)
    )
    ax_donut.text(0, 0.08, f"{pct_neg:.1f}%", ha='center', va='center',
                  fontsize=20, fontweight='bold', color=PALETTE["red"])
    ax_donut.text(0, -0.18, "High-Risk\nLifestyle", ha='center', va='center',
                  fontsize=9, color=PALETTE["subtext"])
    ax_donut.set_title("Population Lifestyle\nDistribution", fontsize=13, fontweight="bold", color=PALETTE["text"])
    legend_patches = [
        mpatches.Patch(color=PALETTE["red"],    label=f"High-Risk (SAD)  {pct_neg:.1f}%"),
        mpatches.Patch(color=PALETTE["yellow"], label=f"Mixed             {pct_mix:.1f}%"),
        mpatches.Patch(color=PALETTE["green"],  label=f"Low-Risk          {pct_pos:.1f}%"),
    ]
    ax_donut.legend(handles=legend_patches, loc='lower center',
                    bbox_to_anchor=(0.5, -0.28), fontsize=8,
                    framealpha=0, labelcolor=PALETTE["subtext"])

    # ── Panel B: Diabetes Rate — High vs Low Risk ─────────────────────────
    ax_bar = fig.add_subplot(gs[0, 1])
    apply_dark_style(fig, ax_bar)

    neg_rate = float(summary.loc['neg_diabetes_rate'])
    pos_rate = float(summary.loc['pos_diabetes_rate'])
    bars = ax_bar.bar(
        ['High-Risk\n(SAD Lifestyle)', 'Low-Risk\n(Healthy Lifestyle)'],
        [neg_rate, pos_rate],
        color=[PALETTE["red"], PALETTE["green"]],
        width=0.5, edgecolor=PALETTE["bg"], linewidth=1.5
    )
    for bar, val in zip(bars, [neg_rate, pos_rate]):
        ax_bar.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.8,
                    f"{val:.1f}%", ha='center', fontsize=13,
                    fontweight='bold', color=PALETTE["text"])
    ax_bar.set_title("Diabetes Prevalence\nby Lifestyle Cohort", fontsize=13, fontweight="bold", color=PALETTE["text"])
    ax_bar.set_ylabel("Diabetes Rate (%)", **FONT_LABEL)
    ax_bar.set_ylim(0, max(neg_rate, pos_rate) * 1.25)
    ax_bar.yaxis.set_major_formatter(mticker.PercentFormatter())
    rr = float(summary.loc['relative_risk_ratio'])
    ax_bar.text(0.5, 0.92, f"Relative Risk: {rr:.1f}×",
                transform=ax_bar.transAxes, ha='center',
                fontsize=10, color=PALETTE["blue"],
                bbox=dict(boxstyle='round,pad=0.3', facecolor=PALETTE["panel"],
                          edgecolor=PALETTE["blue"], alpha=0.8))

    # ── Panel C: BMI Gradient Line ─────────────────────────────────────────
    ax_bmi = fig.add_subplot(gs[0, 2])
    apply_dark_style(fig, ax_bmi)

    bmi_risk['label_clean'] = bmi_risk['BMI_Category'].str.replace('\n', ' ')
    x_pos  = range(len(bmi_risk))
    rates  = bmi_risk['DiabetesRate_pct'].values
    colors_bmi = [PALETTE["blue"], PALETTE["green"], PALETTE["yellow"],
                  "#E67E22", PALETTE["red"]]
    for i in range(len(x_pos) - 1):
        ax_bmi.plot([i, i+1], [rates[i], rates[i+1]],
                    color=PALETTE["border"], linewidth=2, zorder=1)
    for i, (x, y, c) in enumerate(zip(x_pos, rates, colors_bmi)):
        ax_bmi.scatter(x, y, color=c, s=110, zorder=3, edgecolors=PALETTE["bg"], linewidths=1.5)
        ax_bmi.text(x, y + 0.8, f"{y:.1f}%", ha='center', fontsize=8.5,
                    fontweight='bold', color=c)
    ax_bmi.set_xticks(list(x_pos))
    ax_bmi.set_xticklabels(bmi_risk['label_clean'], fontsize=7.5,
                            color=PALETTE["subtext"], rotation=15, ha='right')
    ax_bmi.set_title("Diabetes Risk by\nBMI Category", fontsize=13, fontweight="bold", color=PALETTE["text"])
    ax_bmi.set_ylabel("Diabetes Rate (%)", **FONT_LABEL)
    ax_bmi.yaxis.set_major_formatter(mticker.PercentFormatter())

    # ── Panel D: Lifestyle Gradient (full bottom row) ──────────────────────
    ax_lg = fig.add_subplot(gs[1, :])
    apply_dark_style(fig, ax_lg)

    lg = lg.sort_values('Diabetes_Rate_Pct')
    grad_colors = [PALETTE["green"], PALETTE["yellow"], "#E67E22", PALETTE["red"]]
    hbars = ax_lg.barh(
        lg['Lifestyle_Group'], lg['Diabetes_Rate_Pct'],
        color=grad_colors, edgecolor=PALETTE["bg"], linewidth=1.2, height=0.55
    )
    for bar, val in zip(hbars, lg['Diabetes_Rate_Pct']):
        ax_lg.text(val + 0.3, bar.get_y() + bar.get_height() / 2,
                   f"{val:.1f}%", va='center', fontsize=12,
                   fontweight='bold', color=PALETTE["text"])
    ax_lg.set_title(
        "Lifestyle Risk Gradient — How Diet & Physical Activity Combine to Drive Diabetes Risk",
        fontsize=13, fontweight="bold", color=PALETTE["text"]
    )
    ax_lg.set_xlabel("Diabetes Prevalence (%)", **FONT_LABEL)
    ax_lg.xaxis.set_major_formatter(mticker.PercentFormatter())
    ax_lg.tick_params(axis='y', labelsize=10, colors=PALETTE["text"])
    ax_lg.set_xlim(0, lg['Diabetes_Rate_Pct'].max() * 1.18)
    ax_lg.invert_yaxis()

    add_disclaimer(fig)
    path = "outputs/chart1_lifestyle_risk_gradient.png"
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=PALETTE["bg"])
    plt.close(fig)
    print(f"  ✅ Chart 1 saved → {path}")
    return path


# =============================================================================
# CHART 2 — FEATURE IMPORTANCE IMPACT PLOT
# =============================================================================

def chart_feature_importance():
    fi = pd.read_csv("outputs/feature_importances.csv", index_col=0).squeeze()
    fi = fi.sort_values(ascending=True)

    FEATURE_LABELS = {
        'BMI':         'BMI (Body Mass Index)',
        'HighBP':      'High Blood Pressure',
        'HighChol':    'High Cholesterol',
        'Age':         'Age',
        'PhysActivity':'Physical Activity',
        'Fruits':      'Daily Fruit Consumption',
        'Veggies':     'Daily Vegetable Consumption',
        'Smoker':      'Smoking Status',
    }
    fi.index = [FEATURE_LABELS.get(i, i) for i in fi.index]

    bar_colors = []
    for val in fi.values:
        if val >= fi.max() * 0.70:
            bar_colors.append(PALETTE["red"])
        elif val >= fi.max() * 0.40:
            bar_colors.append(PALETTE["yellow"])
        else:
            bar_colors.append(PALETTE["green"])

    fig, ax = plt.subplots(figsize=(13, 7), facecolor=PALETTE["bg"])
    apply_dark_style(fig, ax)
    fig.subplots_adjust(left=0.30, right=0.93, top=0.86, bottom=0.12)

    bars = ax.barh(fi.index, fi.values * 100,
                   color=bar_colors, edgecolor=PALETTE["bg"],
                   linewidth=1.2, height=0.6)
    for bar, val in zip(bars, fi.values):
        pct = val * 100
        ax.text(pct + 0.15, bar.get_y() + bar.get_height() / 2,
                f"{pct:.1f}%", va='center', fontsize=10.5,
                fontweight='bold', color=PALETTE["text"])

    ax.set_title(
        "What Drives Diabetes Risk?\nRandom Forest Feature Importance — CDC BRFSS Data",
        fontsize=15, fontweight="bold", color=PALETTE["text"], pad=14
    )
    ax.set_xlabel("Relative Importance Score (%)", **FONT_LABEL)
    ax.xaxis.set_major_formatter(mticker.PercentFormatter())
    ax.tick_params(axis='y', labelsize=10.5, colors=PALETTE["text"])
    ax.set_xlim(0, fi.max() * 100 * 1.2)

    legend_patches = [
        mpatches.Patch(color=PALETTE["red"],    label='Dominant driver (>70% of max)'),
        mpatches.Patch(color=PALETTE["yellow"], label='Moderate driver (40–70%)'),
        mpatches.Patch(color=PALETTE["green"],  label='Supporting factor (<40%)'),
    ]
    ax.legend(handles=legend_patches, loc='lower right', fontsize=8.5,
              framealpha=0.2, labelcolor=PALETTE["text"],
              facecolor=PALETTE["panel"], edgecolor=PALETTE["border"])

    fig.text(
        0.62, 0.04,
        "BMI and biometric markers (HighBP, HighChol) — strongly shaped by diet\n"
        "and lifestyle — account for the majority of the model's predictive power.",
        ha='center', fontsize=8.5, color=PALETTE["subtext"], style='italic'
    )
    add_disclaimer(fig)

    path = "outputs/chart2_feature_importance.png"
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=PALETTE["bg"])
    plt.close(fig)
    print(f"  ✅ Chart 2 saved → {path}")
    return path


# =============================================================================
# RUN
# =============================================================================

if __name__ == "__main__":
    print("=" * 65)
    print("  GENERATING PUBLICATION-GRADE VISUALIZATIONS")
    print("  ⚠️  RESEARCH PURPOSES ONLY")
    print("=" * 65 + "\n")

    p1 = chart_lifestyle_gradient()
    p2 = chart_feature_importance()

    print("\n  All charts saved to /outputs/")
    print("  Add these images to your README.md for the GitHub portfolio.\n")
