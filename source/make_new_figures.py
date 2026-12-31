#!/usr/bin/env python3
"""Generate 8 new analytical figures (300 DPI) and export all CSV datasets for:
KSCCN Ten Mega Trends in Modern Warcraft for 2027 (DOI: 10.5281/zenodo.25819033)
"""
import csv, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated")
OUT_FIG = os.path.join(BASE, "new_figures")
OUT_DATA = os.path.join(BASE, "data")
os.makedirs(OUT_FIG, exist_ok=True)
os.makedirs(OUT_DATA, exist_ok=True)

NAVY, SLATE, TEAL, BLUE = "#1B365D", "#2C4A6E", "#0D7A8A", "#2563EB"
AMBER, CRIMSON, GREEN, PURPLE = "#D97706", "#B91C1C", "#15803D", "#6D28D9"
GRAY, LIGHT, BORDER, INK = "#64748B", "#EEF3F8", "#CBD5E1", "#1E293B"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": BORDER, "axes.linewidth": 0.8,
    "text.color": INK, "axes.labelcolor": INK,
    "xtick.color": "#475569", "ytick.color": "#475569",
    "figure.facecolor": "white", "axes.facecolor": "white",
})

def style_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

def save_csv(filename, header, rows):
    with open(os.path.join(OUT_DATA, filename), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def fig02_sipri_spend():
    top10 = [
        ("United States", 954.0, -7.5, 3.1, 33.0),
        ("China (est.)", 336.0, 7.4, 1.7, 12.0),
        ("Russia (est.)", 190.0, 5.9, 7.5, 6.6),
        ("Germany", 114.0, 24.0, 2.3, 3.9),
        ("India", 92.1, 8.9, 2.3, 3.2),
        ("United Kingdom", 89.0, -2.0, 2.4, 3.1),
        ("Ukraine (est.)", 84.1, 20.0, 40.0, 2.9),
        ("Saudi Arabia (est.)", 83.2, 1.4, 6.5, 2.9),
        ("France", 68.0, 1.5, 2.0, 2.4),
        ("Japan", 62.2, 9.7, 1.4, 2.2),
    ]
    regions = [
        ("Americas", 1065.0, -6.6),
        ("Europe", 864.0, 14.0),
        ("Asia & Oceania", 681.0, 8.1),
        ("Middle East", 218.0, 0.0),
        ("Africa", 58.2, 8.5),
    ]
    save_csv("fig02_sipri_top10_2025.csv", ["Country", "Spending_USD_Billion", "Real_Change_2024_2025_Pct", "Share_of_GDP_Pct", "Share_of_World_Pct"], top10)
    save_csv("fig02_sipri_regions_2025.csv", ["Region", "Spending_USD_Billion", "Real_Change_2024_2025_Pct"], regions)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.8), dpi=300, gridspec_kw={"width_ratios": [1.38, 1.0]})
    fig.suptitle("Global Military Expenditure Reached $2,887B in 2025 (+2.9% Real; 2.5% of World GDP)", fontsize=12.4, fontweight="bold", color=NAVY, y=0.98)
    rev = top10[::-1]
    y = np.arange(len(rev))
    cols = [CRIMSON if r[2] >= 15 else (NAVY if r[0].startswith("United States") else TEAL) for r in rev]
    ax1.barh(y, [r[1] for r in rev], color=cols, height=0.68)
    ax1.set_yticks(y); ax1.set_yticklabels([r[0] for r in rev], fontsize=8.8)
    ax1.set_xlabel("2025 Expenditure (Current USD Billions)", fontsize=8.8)
    ax1.set_title("A. Top 10 Military Spenders (with % GDP & YoY Real)", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    ax1.set_xlim(0, 1340); style_ax(ax1); ax1.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev):
        sign = "+" if r[2] > 0 else ""
        lbl = f"${r[1]:.1f}B ({r[3]:.1f}% GDP, {sign}{r[2]:.1f}%)"
        ax1.text(r[1] + 14, i, lbl, va="center", fontsize=7.5, color=INK, fontweight="bold" if r[1] > 150 else "normal")

    r_rev = regions[::-1]
    yr = np.arange(len(r_rev))
    rcols = [CRIMSON if r[2] >= 10 else (AMBER if r[2] < 0 else NAVY) for r in r_rev]
    ax2.barh(yr, [r[1] for r in r_rev], color=rcols, height=0.58)
    ax2.set_yticks(yr); ax2.set_yticklabels([r[0] for r in r_rev], fontsize=9)
    ax2.set_xlabel("2025 Regional Spend (USD Billions)", fontsize=8.8)
    ax2.set_title("B. Regional Totals & YoY Real Change", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    ax2.set_xlim(0, 1450); style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(r_rev):
        chg = f"+{r[2]:.1f}%" if r[2] > 0 else (f"{r[2]:.1f}%" if r[2] < 0 else "~0%")
        ax2.text(r[1] + 20, i, f"${r[1]:.1f}B ({chg})", va="center", fontsize=8.1, fontweight="bold", color=rcols[i])

    fig.text(0.01, 0.01, "Source: SIPRI Military Expenditure Database & Yearbook 2026 (April 2026). Top 5 spenders account for 58% of world total; top 15 for 80%.", fontsize=7.6, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig02_sipri_spend.png"), dpi=300); plt.close(fig)

def fig03_ukraine_drones():
    prod = [
        ("2024\nDelivered", 1.5, NAVY),
        ("2025\nDelivered", 3.0, TEAL),
        ("2025 Domestic\nCapacity", 4.5, SLATE),
        ("2026 Trajectory\n(2.3x Contracts)", 6.5, CRIMSON),
    ]
    mult = [
        ("Interceptor Drones", 5.0, CRIMSON),
        ("Fibre-Optic FPV Drones", 3.3, AMBER),
        ("Reusable Strike Bombers", 3.0, TEAL),
        ("All Drone Contracts (2026)", 2.3, NAVY),
    ]
    save_csv("fig03_ukraine_drone_scaling.csv", ["Metric", "Value", "Unit", "Source"], [
        ("2024 FPV Delivered", 1.5, "Million units", "Ukraine MoD / DPA"),
        ("2025 FPV Delivered", 3.0, "Million units", "Ukraine MoD / DPA"),
        ("2025 Domestic Capacity", 4.5, "Million units/yr", "Ukraine MoD (Mar 2025)"),
        ("2026 Annualised Trajectory", 6.5, "Million units (midpoint 6-7M)", "Ukraine MoD / AeroCorner (Dec 2026)"),
        ("2026 Interceptor Drone Contracts", 5.0, "x YoY multiplier", "Ukraine MoD (21 Dec 2026)"),
        ("2026 Fibre-Optic FPV Contracts", 3.3, "x YoY multiplier", "Ukraine MoD (21 Dec 2026)"),
        ("2026 Reusable Bomber Contracts", 3.0, "x YoY multiplier", "Ukraine MoD (21 Dec 2026)"),
        ("2026 Overall Drone Contract Volume", 2.3, "x YoY multiplier", "Ukraine MoD (21 Dec 2026)"),
    ])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.4), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.suptitle("Industrialised Attritable Mass: Ukraine FPV Drone Scaling & 2026 Contract Multipliers", fontsize=12.1, fontweight="bold", color=NAVY, y=0.98)
    x = np.arange(len(prod))
    b1 = ax1.bar(x, [p[1] for p in prod], color=[p[2] for p in prod], width=0.56)
    ax1.set_xticks(x); ax1.set_xticklabels([p[0] for p in prod], fontsize=8.3)
    ax1.set_ylabel("Millions of FPV Units / Year", fontsize=8.8)
    ax1.set_title("A. Annual FPV Volume & Capacity Ramp (2024–2026)", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    ax1.set_ylim(0, 7.8); style_ax(ax1); ax1.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for b, p in zip(b1, prod):
        lbl = f"~{p[1]:.1f}M" if "Trajectory" in p[0] else f"{p[1]:.1f}M"
        ax1.text(b.get_x() + b.get_width()/2, p[1] + 0.18, lbl, ha="center", fontsize=8.8, fontweight="bold", color=p[2])
    m_rev = mult[::-1]; ym = np.arange(len(m_rev))
    ax2.barh(ym, [m[1] for m in m_rev], color=[m[2] for m in m_rev], height=0.55)
    ax2.set_yticks(ym); ax2.set_yticklabels([m[0] for m in m_rev], fontsize=8.6)
    ax2.set_xlabel("2026 vs. 2025 Contract Volume Multiplier (×)", fontsize=8.8)
    ax2.set_title("B. 2026 Contracting Surge by Drone Class", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    ax2.set_xlim(0, 6.0); ax2.axvline(1.0, color=GRAY, linestyle=":", linewidth=1.0)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, m in enumerate(m_rev):
        ax2.text(m[1] + 0.12, i, f"{m[1]:.1f}×", va="center", fontsize=9.2, fontweight="bold", color=m[2])
    fig.text(0.01, 0.01, "Source: Ministry of Defence of Ukraine & Defence Procurement Agency releases (2025–21 Dec 2026); 2025 also reached ~1,000 interceptors/day & >15,000 UGVs.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig03_ukraine_drones.png"), dpi=300); plt.close(fig)

def fig05_nato_gdp():
    allies = [
        ("Lithuania", 0.88, 5.33, 5.7), ("Estonia", 1.90, 5.10, 2.6),
        ("Latvia", 0.97, 4.92, 2.6), ("Poland", 1.86, 4.68, 53.1),
        ("Greece", 2.24, 3.65, 11.3), ("Denmark", 1.15, 3.49, 17.6),
        ("Sweden", 1.07, 3.22, 24.2), ("United States", 3.71, 3.17, 1032.8),
        ("Türkiye", 1.44, 2.85, 47.6), ("Germany", 1.16, 2.69, 147.0),
        ("United Kingdom", 2.13, 2.56, 110.3), ("France", 1.82, 2.22, 79.8),
        ("NATO Europe & Canada", 1.40, 2.53, 777.1), ("NATO Total ($1,810B)", 2.56, 2.86, 1809.9),
    ]
    save_csv("fig05_nato_defence_gdp_2014_2026.csv", ["Ally_or_Group", "Pct_GDP_2014", "Pct_GDP_2026_Est", "Spend_2026_USD_Billion"], allies)
    rev = allies[::-1]; y = np.arange(len(rev))
    fig, ax = plt.subplots(figsize=(9.8, 5.5), dpi=300)
    for i, (name, v14, v26, usd) in enumerate(rev):
        c = CRIMSON if v26 >= 3.5 else (TEAL if name.startswith("NATO") else NAVY)
        ax.plot([v14, v26], [i, i], color=c, linewidth=2.2, alpha=0.75, zorder=2)
        ax.scatter(v14, i, color="#94A3B8", s=42, zorder=3)
        ax.scatter(v26, i, color=c, s=58, zorder=4)
        ax.text(max(v14, v26) + 0.12, i, f"{v26:.2f}% (${usd:,.1f}B)", va="center", fontsize=8.0, fontweight="bold" if (v26 >= 3.5 or name.startswith("NATO")) else "normal", color=c)
    ax.axvline(2.0, color=AMBER, linestyle="--", linewidth=1.2, alpha=0.85)
    ax.text(2.04, len(rev) - 0.35, "2.0% Wales Floor", fontsize=7.8, color=AMBER, fontweight="bold")
    ax.axvline(3.5, color=CRIMSON, linestyle="--", linewidth=1.2, alpha=0.85)
    ax.text(3.54, len(rev) - 0.35, "3.5% Core-Defence Benchmark", fontsize=7.8, color=CRIMSON, fontweight="bold")
    ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rev], fontsize=8.8)
    ax.set_xlabel("Defence Expenditure (% of GDP)", fontsize=9.2); ax.set_xlim(0, 6.95)
    fig.suptitle("NATO Rearmament Shift (2014 vs. 2026 Est.): Five Allies Exceed 3.5% GDP ($1.81T Total)", fontsize=11.6, fontweight="bold", color=NAVY, y=0.98)
    style_ax(ax); ax.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    handles = [
        plt.Line2D([0],[0], marker="o", color="w", markerfacecolor="#94A3B8", markersize=7, label="2014 (% GDP)"),
        plt.Line2D([0],[0], marker="o", color="w", markerfacecolor=NAVY, markersize=7, label="2026 Est. (<3.5% GDP)"),
        plt.Line2D([0],[0], marker="o", color="w", markerfacecolor=CRIMSON, markersize=7, label="2026 Est. (≥3.5% GDP)"),
        plt.Line2D([0],[0], marker="o", color="w", markerfacecolor=TEAL, markersize=7, label="Alliance Aggregate"),
    ]
    ax.legend(handles=handles, loc="lower right", frameon=True, fontsize=8.0)
    fig.text(0.01, 0.01, "Source: NATO, Defence Investment of NATO Countries (2014–2026), cut-off 3 July 2026. 30 of 31 armed allies meet or exceed 2.0% GDP in 2026.", fontsize=7.6, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig05_nato_gdp.png"), dpi=300); plt.close(fig)

def fig07_minerals_arms():
    minerals = [("Gallium", 99, 99), ("Rare Earths", 69, 91), ("Natural Graphite", 78, 90), ("Tungsten", 79, 82), ("Lithium", 21, 65), ("Cobalt", 1, 76)]
    arms_exp = [("United States", 42.0, "+27%"), ("France", 9.8, "+21%"), ("Russia", 6.8, "-64%"), ("Germany", 5.7, "+15%"), ("China", 5.6, "+11%"), ("Italy", 5.1, "+157%")]
    save_csv("fig07_minerals_china_share.csv", ["Mineral", "China_Mining_Share_Pct_USGS2026", "China_Refining_Share_Pct_IEA_CFR"], minerals)
    save_csv("fig07_sipri_arms_exporters_2021_2025.csv", ["Exporter", "World_Share_Pct", "Change_vs_2016_2020"], arms_exp)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.6), dpi=300, gridspec_kw={"width_ratios": [1.18, 1.0]})
    fig.suptitle("Supply-Chain Asymmetry: Mineral Refining Bottlenecks & Global Arms Transfer Concentration", fontsize=11.9, fontweight="bold", color=NAVY, y=0.98)
    ym = np.arange(len(minerals)); h = 0.36; mrev = minerals[::-1]
    ax1.barh(ym + h/2, [m[1] for m in mrev], height=h, color=SLATE, label="China Mine Share (USGS 2026)")
    ax1.barh(ym - h/2, [m[2] for m in mrev], height=h, color=CRIMSON, label="China Refining Share (IEA/CFR)")
    ax1.set_yticks(ym); ax1.set_yticklabels([m[0] for m in mrev], fontsize=8.8)
    ax1.set_xlabel("Share of Global Output (%)", fontsize=8.8); ax1.set_xlim(0, 118); ax1.axvline(50, color=GRAY, linestyle=":", linewidth=1.0)
    ax1.set_title("A. Mining vs. Refining Concentration in China", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, m in enumerate(mrev):
        ax1.text(m[1] + 1.5, i + h/2, f"{m[1]}%", va="center", fontsize=7.6, color=SLATE, fontweight="bold")
        ax1.text(m[2] + 1.5, i - h/2, f"{m[2]}%", va="center", fontsize=7.6, color=CRIMSON, fontweight="bold")
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.17), ncol=2, fontsize=7.4, frameon=True)
    erev = arms_exp[::-1]; ye = np.arange(len(erev))
    ecols = [NAVY if e[0] == "United States" else (CRIMSON if e[2].startswith("-") else TEAL) for e in erev]
    ax2.barh(ye, [e[1] for e in erev], height=0.58, color=ecols)
    ax2.set_yticks(ye); ax2.set_yticklabels([e[0] for e in erev], fontsize=8.8)
    ax2.set_xlabel("Share of Global Major Arms Exports, 2021–2025 (%)", fontsize=8.6); ax2.set_xlim(0, 58)
    ax2.set_title("B. Top 6 Arms Exporters (SIPRI 2021–2025)", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, e in enumerate(erev):
        ax2.text(e[1] + 0.9, i, f"{e[1]:.1f}% ({e[2]})", va="center", fontsize=8.2, fontweight="bold", color=ecols[i])
    fig.text(0.01, 0.01, "Sources: USGS Mineral Commodity Summaries 2026 (doi:10.3133/mcs2026); IEA/CFR refining benchmarks; SIPRI Arms Transfers Database (March 2026, +9.2% global volume).", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.08, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig07_minerals_arms.png"), dpi=300); plt.close(fig)

def fig08_subsea_cables():
    faults = [("Fishing & Anchors\n(Deniability Band)", 75.0, AMBER), ("Natural Hazards\n(Seismic/Abrasion)", 15.0, TEAL), ("Component / Other /\nSuspected Sabotage", 10.0, CRIMSON)]
    save_csv("fig08_subsea_cable_faults_and_outages.csv", ["Category", "Value", "Unit", "Source"], [
        ("Fishing Gear & Anchors (midpoint of 70-80%)", 75, "% of 150-200 annual faults", "ICPC / TeleGeography"),
        ("Natural Hazards (Seismic/Abrasion)", 15, "% of annual faults", "ICPC / TeleGeography"),
        ("Component / Other / Suspected Sabotage", 10, "% of annual faults", "ICPC / TeleGeography"),
        ("Taiwan-Matsu No. 2 Outage (2026)", 79, "Days offline", "Taiwan MODA / press"),
        ("Bay of Bengal SMW5 Outage (2024)", 69, "Days offline (cabotage/permitting)", "Regional telecom audit"),
        ("Windward Q2 2026 Slow-Speed Events Near Cables", 34081, "Events", "Windward Maritime AI Q2 2026"),
        ("Dark-Fleet Composition Surge Near Cables", 80.6, "% increase", "Windward Maritime AI Q2 2026"),
    ])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.15]})
    fig.suptitle("Undersea Nervous System: 694 Cable Systems Carry ~99% of Intercontinental Data Under High Anchor Risk", fontsize=11.3, fontweight="bold", color=NAVY, y=0.98)
    xf = np.arange(len(faults))
    b1 = ax1.bar(xf, [f[1] for f in faults], color=[f[2] for f in faults], width=0.54)
    ax1.set_xticks(xf); ax1.set_xticklabels([f[0] for f in faults], fontsize=8.0)
    ax1.set_ylabel("Share of 150–200 Annual Faults (%)", fontsize=8.6); ax1.set_ylim(0, 95)
    ax1.set_title("A. Global Subsea Cable Fault Attribution", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER)
    for bar, lbl, f in zip(b1, ["70–80%\n(75% mid)", "~15%", "~10%"], faults):
        ax1.text(bar.get_x() + bar.get_width()/2, f[1] + 2.2, lbl, ha="center", fontsize=8.2, fontweight="bold", color=f[2])
    y2 = np.arange(2); o_vals = [79, 69]; o_cols = [CRIMSON, AMBER]
    ax2.barh(y2, o_vals, color=o_cols, height=0.42)
    ax2.set_yticks(y2); ax2.set_yticklabels(["Taiwan–Matsu No. 2\n(Mar–May 2026 Cut)", "Bay of Bengal SMW5\n(2024 Cabotage Delay)"], fontsize=8.5)
    ax2.set_xlabel("Verified Outage Duration (Days)", fontsize=8.6); ax2.set_xlim(0, 98); ax2.set_ylim(-1.1, 1.55)
    ax2.set_title("B. Documented Outage Durations & 2026 Threat Signals", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, v in enumerate(o_vals):
        ax2.text(v + 2.0, i, f"{v} days", va="center", fontsize=9.0, fontweight="bold", color=o_cols[i])
    box_txt = "Late-2026 Maritime Risk Signals:\n• 34,081 slow-speed vessel events near cables (Q2 2026)\n• +80.6% surge in high-risk dark-fleet composition\n• Only ~30 dedicated cable-repair vessels worldwide"
    ax2.text(2, -0.95, box_txt, fontsize=7.8, color=INK, bbox=dict(boxstyle="round,pad=0.45", facecolor=LIGHT, edgecolor=BORDER, linewidth=0.8), va="bottom")
    fig.text(0.01, 0.01, "Sources: TeleGeography (2025/2026); ICPC fault attribution; Windward Maritime AI Q2 2026 Report; Taiwan MODA & regional telecom audits.", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig08_subsea_cables.png"), dpi=300); plt.close(fig)

def fig09_orbital_launches():
    yrs = [2020, 2021, 2022, 2023, 2024, 2025]
    us, cn, ru, ot, tot = [44,51,87,109,154,193], [39,55,64,67,68,92], [17,25,21,19,17,17], [14,14,14,28,20,22], [114,145,186,223,259,324]
    l2026 = [("United States", 173, 56.0, NAVY), ("China", 99, 32.0, CRIMSON), ("Russia", 19, 6.1, AMBER), ("Europe (ESA/EU)", 9, 2.9, TEAL), ("India", 4, 1.3, GREEN), ("Japan", 4, 1.3, SLATE), ("South Korea", 1, 0.3, PURPLE)]
    save_csv("fig09_orbital_launches_2020_2025.csv", ["Year", "Total_Attempts", "United_States", "China", "Russia", "Others"], list(zip(yrs, tot, us, cn, ru, ot)))
    save_csv("fig09_orbital_launches_2026_by_country.csv", ["Country_or_Bloc", "Launches_2026_to_Dec30", "Share_Pct"], [(r[0], r[1], r[2]) for r in l2026])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 4.5), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.suptitle("Orbital Cadence Tripled Since 2020 as US and China Account for 88% of 2026 Launches", fontsize=11.9, fontweight="bold", color=NAVY, y=0.98)
    x = np.arange(len(yrs))
    ax1.bar(x, us, color=NAVY, width=0.58, label="United States")
    ax1.bar(x, cn, bottom=us, color=CRIMSON, width=0.58, label="China")
    b_ru = np.array(us) + np.array(cn)
    ax1.bar(x, ru, bottom=b_ru, color=AMBER, width=0.58, label="Russia")
    ax1.bar(x, ot, bottom=b_ru + np.array(ru), color="#94A3B8", width=0.58, label="All Others")
    for i, t in enumerate(tot): ax1.text(i, t + 6, str(t), ha="center", fontsize=8.4, fontweight="bold", color=INK)
    ax1.set_xticks(x); ax1.set_xticklabels([str(y) for y in yrs], fontsize=8.8)
    ax1.set_ylabel("Orbital Launch Attempts / Year", fontsize=8.8); ax1.set_ylim(0, 370)
    ax1.set_title("A. Annual Orbital Launches (2020–2025; +25% in 2025)", fontsize=9.5, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="y", linestyle="--", alpha=0.35, color=BORDER); ax1.legend(loc="upper left", fontsize=7.8, frameon=True)
    rev = l2026[::-1]; y2 = np.arange(len(rev))
    ax2.barh(y2, [r[1] for r in rev], color=[r[3] for r in rev], height=0.6)
    ax2.set_yticks(y2); ax2.set_yticklabels([r[0] for r in rev], fontsize=8.6)
    ax2.set_xlabel("2026 Launches (through 30 Dec 2026)", fontsize=8.6); ax2.set_xlim(0, 232)
    ax2.set_title("B. 2026 Launch Concentration (58 Military/Intel)", fontsize=9.5, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax2.text(r[1] + 3, i, f"{r[1]} ({r[2]:.1f}%)", va="center", fontsize=8.2, fontweight="bold", color=r[3])
    fig.text(0.01, 0.01, "Source: The Space Devs — Launch Library 2 (updated 30 December 2026; orbital attempts, excluding suborbital flights).", fontsize=7.6, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig09_orbital_launches.png"), dpi=300); plt.close(fig)

def fig11_token_tax():
    rows = [
        ("GPT-2", 13.32, 1.23, 9.72, 94.5, 10.3, 100),
        ("Llama 3 (3.1/3.2)", 8.14, 1.24, 5.91, 34.9, 16.9, 93),
        ("Qwen 2.5", 7.12, 1.26, 5.10, 26.0, 19.6, 81),
        ("Gemma 2", 3.70, 1.23, 2.71, 7.3, 36.9, 39),
        ("Mistral Tekken", 2.77, 1.27, 1.97, 3.9, 50.8, 31),
        ("Gemma 3", 1.68, 1.24, 1.22, 1.5, 82.0, 7),
        ("Indic-Tuned Compact LLM", 1.62, 1.24, 1.18, 1.4, 84.7, 11),
    ]
    save_csv("fig11_token_tax_audit_2026.csv", ["Model_Tokenizer", "Low_Resource_Tokens_Per_Word", "English_Tokens_Per_Word", "Tokenization_Premium_x", "Quadratic_Attention_Penalty_x", "Effective_Context_Capacity_Pct_of_English", "Syllable_Aksharas_Split_Pct"], rows)
    rev = rows[::-1]; y = np.arange(len(rev))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5), dpi=300)
    fig.suptitle("Token Tax 2.0: Low-Resource Brahmic-Script Compute Penalty & Context Compression (2026 Audit)", fontsize=11.5, fontweight="bold", color=NAVY, y=0.98)
    cols1 = [GREEN if r[5] >= 80 else (AMBER if r[5] >= 35 else CRIMSON) for r in rev]
    ax1.barh(y, [r[5] for r in rev], color=cols1, height=0.58)
    ax1.set_yticks(y); ax1.set_yticklabels([r[0] for r in rev], fontsize=8.6)
    ax1.set_xlabel("Effective Context Window (% of English)", fontsize=8.6); ax1.set_xlim(0, 118); ax1.axvline(100, color=GRAY, linestyle=":", linewidth=1.0)
    ax1.set_title("A. Effective Reasoning Context Capacity", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax1); ax1.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax1.text(r[5] + 1.5, i, f"{r[5]:.1f}% ({r[3]:.2f}× tok)", va="center", fontsize=7.9, fontweight="bold", color=cols1[i])
    cols2 = [GREEN if r[4] <= 2.0 else (AMBER if r[4] <= 10.0 else CRIMSON) for r in rev]
    ax2.barh(y, [r[4] for r in rev], color=cols2, height=0.58); ax2.set_xscale("log")
    ax2.set_yticks(y); ax2.set_yticklabels(["" for _ in rev])
    ax2.set_xlabel("Quadratic Attention Compute Penalty (×, Log Scale)", fontsize=8.6); ax2.set_xlim(1.0, 380)
    ax2.set_title("B. Quadratic Attention Cost & Aksharas Split (%)", fontsize=9.6, fontweight="bold", color=SLATE, pad=8)
    style_ax(ax2); ax2.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    for i, r in enumerate(rev): ax2.text(r[4] * 1.12, i, f"{r[4]:.1f}× ({r[6]}% split)", va="center", fontsize=7.9, fontweight="bold", color=cols2[i])
    fig.text(0.01, 0.01, "Source: Empirical 2026 Low-Resource Brahmic-Script Tokenizer Audit (see Table 3); quadratic attention penalty scales as (tokenisation premium)².", fontsize=7.5, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig11_token_tax.png"), dpi=300); plt.close(fig)

def fig13_coupling_timeline():
    labels = [f"T{i}" for i in range(1, 11)]
    names = ["T1 Attritable Mass", "T2 Salvo Crisis", "T3 AI Kill Webs", "T4 Mineral/Energetics", "T5 Maritime/Subsea", "T6 PNT & Space", "T7 PQC Gate", "T8 Cyber-Agentic", "T9 Cognitive/LLM", "T10 Energy Descent"]
    mat = np.array([[0,3,3,3,2,3,1,2,1,2],[3,0,2,3,2,2,1,1,1,2],[3,2,0,1,2,3,2,3,3,2],[3,3,1,0,2,2,1,1,0,3],[2,2,2,2,0,3,2,2,1,3],[3,2,3,2,3,0,3,2,1,2],[1,1,2,1,2,3,0,3,1,1],[2,1,3,1,2,2,3,0,3,2],[1,1,3,0,1,1,1,3,0,1],[2,2,2,3,3,2,1,2,1,0]])
    save_csv("fig13_coupling_matrix_illustrative.csv", ["Trend"] + labels, [[names[i]] + mat[i].tolist() for i in range(10)])
    signposts = [
        ("Q1 2027 (1 Jan)", "NSA CNSA 2.0 Hardware PQC Gate", "New NSS defence/network gear must support ML-KEM/ML-DSA"),
        ("Q1 2027 (12 Jan)", "EU Data Act Switching-Fee Ban", "Contractual cloud & C2 exit rights set global benchmark"),
        ("Q2 2027", "Subsea & Maritime MDA Tests", "SEA-ME-WE 6 activation; Baltic/Arctic & BIMSTEC MDA drills"),
        ("Q3 2027", "Directed-Energy & OSNMA Trials", "UK DragonFire Type 45 fitting; Galileo OSNMA & quantum PNT"),
        ("Q4 2027", "UNGA / CCW LAWS & Agentic Audits", "AI kill-web verification norms; DC-GP cyber-agentic gates"),
    ]
    save_csv("fig13_2027_signpost_timeline.csv", ["Quarter", "Milestone", "Operational_Significance"], signposts)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.9), dpi=300, gridspec_kw={"width_ratios": [1.05, 1.15]})
    fig.suptitle("Synthesis: Illustrative Cross-Domain Coupling Matrix & 2027 Operational Signpost Timeline", fontsize=11.8, fontweight="bold", color=NAVY, y=0.98)
    cmap = matplotlib.colors.ListedColormap(["#F8FAFC", "#CBD5E1", "#3B82F6", "#B91C1C"])
    im = ax1.imshow(mat, cmap=cmap, vmin=0, vmax=3)
    ax1.set_xticks(np.arange(10)); ax1.set_yticks(np.arange(10))
    ax1.set_xticklabels(labels, fontsize=8.0, fontweight="bold"); ax1.set_yticklabels(names, fontsize=7.6)
    ax1.set_title("A. Illustrative KSCCN Coupling Matrix (0=Low to 3=Critical)", fontsize=8.9, fontweight="bold", color=SLATE, pad=8)
    for i in range(10):
        for j in range(10):
            if i != j: ax1.text(j, i, str(mat[i, j]), ha="center", va="center", fontsize=7.2, color="white" if mat[i, j] >= 2 else INK, fontweight="bold" if mat[i, j] == 3 else "normal")
    cbar = fig.colorbar(im, ax=ax1, fraction=0.042, pad=0.03, ticks=[0.37, 1.12, 1.87, 2.62])
    cbar.ax.set_yticklabels(["0 Weak", "1 Mod", "2 Strong", "3 Direct"], fontsize=7.0)
    ax2.axis("off"); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10)
    ax2.set_title("B. 2027 Strategic Signpost Timeline (Q1–Q4 2027)", fontsize=9.2, fontweight="bold", color=SLATE, pad=8)
    ax2.plot([0.8, 0.8], [1.0, 9.0], color=NAVY, linewidth=2.2)
    tcols = [CRIMSON, NAVY, AMBER, TEAL, GREEN]
    for idx, (q, title, desc) in enumerate(signposts):
        yp = 8.6 - idx * 1.85
        ax2.scatter(0.8, yp, s=90, color=tcols[idx], zorder=5)
        ax2.text(1.3, yp + 0.24, f"{q} — {title}", fontsize=8.5, fontweight="bold", color=tcols[idx], va="center")
        ax2.text(1.3, yp - 0.34, desc, fontsize=7.6, color=INK, va="center")
    fig.text(0.01, 0.01, "Note: Panel A is an illustrative KSCCN structural coupling schematic derived from Trends 1–10; Panel B summarises verifiable 2027 regulatory and operational signposts.", fontsize=7.4, color=GRAY)
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    plt.savefig(os.path.join(OUT_FIG, "fig13_coupling_timeline.png"), dpi=300); plt.close(fig)

def export_remaining_csvs():
    save_csv("fig01_ksccn_warcraft_stack.csv", ["Stratum", "Name", "Included_Trends", "Core_Mechanisms"], [
        (5, "Cognitive & Semantic Apex", "Trend 9", "Cognitive Warfare; Fluid Institutionalism; Token Tax 2.0"),
        (4, "Algorithmic C2 & Cyber-Agentic Plane", "Trends 3, 8", "AI Kill Webs & Verification; Palimpsestic Agent Defence"),
        (3, "Spacetime & Cryptographic Spine", "Trends 6, 7", "Post-IP Geo-Temporal PNT; Dual-Clock PQC Agility"),
        (2, "Autonomous & Maritime Edge", "Trends 1, 2, 5", "Attritable Mass & C-UAS; Salvo Economics; USV Fleets & Subsea CUI"),
        (1, "Industrial & Energy Substrate", "Trends 4, 10", "Mineral & Munitions Base; Energy-Chokepoint Effective Descent"),
    ])
    save_csv("fig04_iran_war_depletion_and_costs.csv", ["Panel", "System", "Category", "Value", "Unit", "Source"], [
        ("A", "THAAD (Gulf Partners)", "Defensive Interceptor", 60.0, "% pre-war stock depleted (16 days)", "RUSI / Payne Institute"),
        ("A", "Blue Sparrow ALBM (Israel)", "Offensive Strike", 56.0, "% pre-war stock depleted", "RUSI / Payne Institute"),
        ("A", "THAAD (Israel)", "Defensive Interceptor", 45.8, "% pre-war stock depleted", "RUSI / Payne Institute"),
        ("A", "THAAD (U.S.)", "Defensive Interceptor", 39.6, "% pre-war stock depleted", "RUSI / Payne Institute"),
        ("A", "Patriot PAC-3 (Gulf Partners)", "Defensive Interceptor", 32.1, "% pre-war stock depleted (1,285 fired)", "RUSI / Payne Institute"),
        ("A", "GBU-57 MOP (U.S.)", "Offensive Strike", 32.0, "% pre-war stock depleted", "RUSI / Payne Institute"),
        ("A", "JASSM / JASSM-ER (U.S.)", "Offensive Strike", 26.1, "% pre-war stock depleted", "RUSI / Payne Institute"),
        ("A", "SM-2 / SM-3 / SM-6 (U.S. Navy)", "Defensive Interceptor", 17.2, "% pre-war stock depleted", "RUSI / Payne Institute"),
        ("A", "Tomahawk TLAM (U.S.)", "Offensive Strike", 16.7, "% pre-war stock depleted", "RUSI / Payne Institute"),
        ("B", "Sting Interceptor Drone", "Rebalanced Defence", 2500, "USD unit cost", "MigFlug / Defense One"),
        ("B", "Shahed-136 OWA Drone (midpoint)", "Offensive Saturation", 35000, "USD unit cost ($20k-$50k)", "RUSI / Payne Institute"),
        ("B", "GLSDB Guided Bomb", "Precision Munition", 40000, "USD unit cost", "Defense One"),
        ("B", "M982 Excalibur Shell", "Precision Munition", 100000, "USD unit cost", "Defense One"),
        ("B", "GMLRS Rocket", "Precision Munition", 160000, "USD unit cost", "Defense One"),
        ("B", "Patriot PAC-3 MSE (midpoint)", "Legacy Exquisite Defence", 3850000, "USD unit cost ($3.7M-$4.0M)", "Lockheed Martin / Defence Arabia"),
    ])
    save_csv("fig06_artillery_and_minerals.csv", ["Panel", "Item", "Value", "Unit", "Source"], [
        ("A", "Russia 122/152mm (Est. 2025/26)", 4.20, "Million rounds/yr", "Atlas Institute / CEPA"),
        ("A", "US + EU Combined (End-2026 Midpoint)", 2.28, "Million rounds/yr (2.10-2.46M)", "CES Intelligence / CEPA"),
        ("A", "EU 155mm ASAP Target", 2.00, "Million rounds/yr", "EU Commission"),
        ("A", "EU 155mm (End-2026 Midpoint)", 1.65, "Million rounds/yr (1.50-1.80M)", "CEPA"),
        ("A", "US 155mm Original Target", 1.20, "Million rounds/yr", "U.S. Army"),
        ("A", "US 155mm (End-2026 Midpoint)", 0.63, "Million rounds/yr (0.60-0.66M)", "U.S. DoD IG"),
        ("A", "US 155mm (Mar 2026 IG Actual)", 0.43, "Million rounds/yr", "U.S. DoD IG"),
        ("B", "Gallium Refining (China Share)", 99.5, "% global share (99-100%)", "CFR / USGS"),
        ("B", "Permanent Magnets HREE (China Share)", 94.0, "% global share", "CFR / IEA"),
        ("B", "Rare Earth Refining Overall (China Share)", 91.0, "% global share", "CFR / IEA"),
        ("B", "Battery Cathode Material CAM (China Share)", 87.0, "% global share", "CFR / IEA"),
        ("B", "Global Drone Ecosystem (China Share)", 85.0, "% global share (80-90%)", "CSIS / CFR"),
        ("B", "Lithium-Ion Batteries (China Share)", 80.0, "%+ global share", "IEA"),
        ("B", "Cobalt Refining (China Share)", 76.0, "% global share", "IEA / USGS"),
        ("B", "EU Nitrocellulose Cotton Linters (China Share)", 70.0, "%+ global share", "CEPA"),
    ])
    save_csv("fig10_digital_fractures_2026.csv", ["Panel", "Metric", "Value", "Unit", "Source"], [
        ("A", "Africa Mobile IP Geolocation Failure (>100 km)", 69.0, "% (range 66-72%)", "CoderLegion Post-IP Audit 2026"),
        ("A", "Asia Mobile IP Geolocation Failure (>100 km)", 57.0, "% (range 53-61%)", "CoderLegion Post-IP Audit 2026"),
        ("A", "Europe Mobile IP Geolocation Failure (>100 km)", 14.5, "% (range 9-20%)", "CoderLegion Post-IP Audit 2026"),
        ("A", "Global BGP ASPA Coverage", 4.6, "% (4,135 / 89,880 ASNs)", "CoderLegion Post-IP Audit 2026"),
        ("B", "ECDSA P-256 Signature Size", 64, "Bytes (1.0x)", "NIST"),
        ("B", "ML-DSA-44 Signature Size (FIPS 204)", 2420, "Bytes (37.8x)", "NIST FIPS 204"),
        ("B", "ML-DSA-65 Signature Size (FIPS 204)", 3309, "Bytes (51.7x)", "NIST FIPS 204"),
        ("B", "ML-DSA-87 Signature Size (CNSA 2.0)", 4627, "Bytes (72.3x)", "NSA CNSA 2.0"),
        ("B", "SLH-DSA Min Signature Size (FIPS 205)", 7856, "Bytes (122.8x)", "NIST FIPS 205"),
        ("B", "SLH-DSA Max Signature Size (FIPS 205)", 49856, "Bytes (779.0x)", "NIST FIPS 205"),
        ("C", "2027 Agentic AI Spend", 382.7, "USD Billion", "Gartner Q3 2026"),
        ("C", "2027 Dedicated AI Security Spend", 4.8, "USD Billion ($1:$79.73 ratio)", "Gartner Q3 2026"),
        ("C", "Defensive Agent Patching (Unconstrained)", 54.3, "% success", "Microsoft / MashDigi 2026"),
        ("C", "Defensive Agent Patching (Live-Service Constrained)", 15.2, "% success (-39.1 pp)", "Microsoft / MashDigi 2026"),
    ])
    save_csv("fig12_global_south_resilience_scorecard.csv", ["Panel", "Item", "Value_1", "Value_2", "Unit", "Source"], [
        ("A", "Algeria", 8.8, 25.4, "% GDP / USD B", "SIPRI April 2026"),
        ("A", "Saudi Arabia", 6.5, 83.2, "% GDP / USD B", "SIPRI April 2026"),
        ("A", "South Korea", 2.6, 47.8, "% GDP / USD B", "SIPRI April 2026"),
        ("A", "World Average", 2.5, 2887.0, "% GDP / USD B", "SIPRI April 2026"),
        ("A", "India", 2.3, 92.1, "% GDP / USD B", "SIPRI April 2026"),
        ("A", "Türkiye", 1.9, 30.0, "% GDP / USD B", "SIPRI April 2026"),
        ("A", "China (est.)", 1.7, 336.0, "% GDP / USD B", "SIPRI April 2026"),
        ("B", "Malaysia", 23, "", "Active subsea cable landings", "TeleGeography"),
        ("B", "India", 19, "", "Active subsea cable landings", "TeleGeography"),
        ("B", "Sri Lanka", 10, "", "Active subsea cable landings", "TeleGeography"),
        ("B", "Dual-Cable Bay of Bengal Littoral", 2, "", "Active subsea cable landings", "TeleGeography / Regional Audit"),
        ("C", "10 MW Hub @ $10.0/MMBtu (Air vs Liquid)", 7.89, 5.45, "USD M/yr (Save $2.44M/yr)", "KSCCN CCGT Cooling Model"),
        ("C", "10 MW Hub @ $16.5/MMBtu (Air vs Liquid)", 13.02, 9.00, "USD M/yr (Save $4.02M/yr)", "KSCCN CCGT Cooling Model"),
        ("C", "10 MW Hub @ $28.0/MMBtu (Air vs Liquid)", 22.10, 15.27, "USD M/yr (Save $6.83M/yr)", "KSCCN CCGT Cooling Model"),
    ])
    save_csv("table04_sipri_top15_2025.csv", ["Rank", "Country", "Spending_USD_B", "Real_Change_Pct", "Share_of_GDP_Pct", "Share_of_World_Pct"], [
        (1, "United States", 954.0, -7.5, 3.1, 33.0), (2, "China (est.)", 336.0, 7.4, 1.7, 12.0),
        (3, "Russia (est.)", 190.0, 5.9, 7.5, 6.6), (4, "Germany", 114.0, 24.0, 2.3, 3.9),
        (5, "India", 92.1, 8.9, 2.3, 3.2), (6, "United Kingdom", 89.0, -2.0, 2.4, 3.1),
        (7, "Ukraine (est.)", 84.1, 20.0, 40.0, 2.9), (8, "Saudi Arabia (est.)", 83.2, 1.4, 6.5, 2.9),
        (9, "France", 68.0, 1.5, 2.0, 2.4), (10, "Japan", 62.2, 9.7, 1.4, 2.2),
        (11, "Israel", 48.3, -4.9, 7.8, 1.7), (12, "Italy", 48.1, 20.0, 1.9, 1.7),
        (13, "South Korea", 47.8, 2.6, 2.6, 1.7), (14, "Poland", 46.8, 23.0, 4.5, 1.6),
        (15, "Spain", 40.2, 50.0, 2.1, 1.4),
    ])
    save_csv("table06_sipri_arms_transfers_2021_2025.csv", ["Role", "Rank", "Country", "World_Share_Pct", "Change_vs_2016_2020_Pct"], [
        ("Exporter", 1, "United States", 42.0, "+27%"), ("Exporter", 2, "France", 9.8, "+21%"),
        ("Exporter", 3, "Russia", 6.8, "-64%"), ("Exporter", 4, "Germany", 5.7, "+15%"),
        ("Exporter", 5, "China", 5.6, "+11%"), ("Exporter", 6, "Italy", 5.1, "+157%"),
        ("Exporter", 7, "Israel", 4.4, "+56%"), ("Exporter", 8, "United Kingdom", 3.4, "+13%"),
        ("Exporter", 9, "South Korea", 3.0, "+24%"), ("Exporter", 10, "Spain", 2.3, "+6.7%"),
        ("Importer", 1, "Ukraine", 9.7, "up from 0.1%"), ("Importer", 2, "India", 8.2, "-4.0%"),
        ("Importer", 3, "Saudi Arabia", 6.8, "-31%"), ("Importer", 4, "Qatar", 6.4, "+106%"),
        ("Importer", 5, "Pakistan", 4.2, "+66%"), ("Importer", 6, "Japan", 3.9, "+76%"),
    ])
    with open(os.path.join(OUT_DATA, "README.md"), "w", encoding="utf-8") as f:
        f.write("# Datasets — Ten Mega Trends in Modern Warcraft for 2027 (KSCCN)\n\n")
        f.write("- **Author:** Dr Syed Muntasir Mamun (ORCID: 0000-0001-6845-2853)\n")
        f.write("- **Date:** 31 December 2026\n")
        f.write("- **DOI:** https://doi.org/10.5281/zenodo.25819033\n")
        f.write("- **Licence:** CC BY 4.0\n\n")
        f.write("Contains CSV datasets for all 13 figures and 7 tables in the working paper.\n")

if __name__ == "__main__":
    fig02_sipri_spend()
    fig03_ukraine_drones()
    fig05_nato_gdp()
    fig07_minerals_arms()
    fig08_subsea_cables()
    fig09_orbital_launches()
    fig11_token_tax()
    fig13_coupling_timeline()
    export_remaining_csvs()
    print("Generated 8 new figures in", OUT_FIG)
    print("Exported", len(os.listdir(OUT_DATA)), "files in", OUT_DATA)