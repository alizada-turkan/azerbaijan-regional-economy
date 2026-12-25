"""Where does Azerbaijan stand against its neighbours?

Compares Azerbaijan with the median of Georgia, Kazakhstan, Turkiye and
Uzbekistan, using World Bank indicators for 1995-2025.

Run:  python analysis.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
YEAR = 2023
NEIGHBOURS = ["GEO", "KAZ", "TUR", "UZB"]

# Comparable macro indicators only: shares of GDP and annual GDP growth.
# Absolute sizes (GDP, population) are left out, because a big country
# always "wins" those comparisons.
MACRO = {
    "NY.GDP.MKTP.KD.ZG": "GDP growth",
    "BX.KLT.DINV.WD.GD.ZS": "Foreign direct investment, net inflows",
    "NV.IND.TOTL.ZS": "Industry, value added",
    "NV.SRV.TOTL.ZS": "Services, value added",
    "NV.AGR.TOTL.ZS": "Agriculture, value added",
    "NE.EXP.GNFS.ZS": "Exports",
    "NE.IMP.GNFS.ZS": "Imports",
    "NE.GDI.TOTL.ZS": "Gross capital formation",
    "SE.XPD.TOTL.GD.ZS": "Education expenditure",
    "SH.XPD.CHEX.GD.ZS": "Health expenditure",
}

BLUE, GREY, INK, MUTED = "#257de0", "#9a9a9a", "#191919", "#666666"


def load():
    return pd.read_csv(HERE / "data" / "worldbank-caucasus.csv")


def add_gap(df):
    """One row per indicator and year: Azerbaijan, neighbours' median, gap."""
    wide = df.pivot(index=["indicator_code", "year"],
                    columns="country_code", values="value")
    out = pd.DataFrame({
        "azerbaijan": wide["AZE"],
        # median() skips missing values; neighbours_n shows how many were used
        "neighbour_median": wide[NEIGHBOURS].median(axis=1),
        "neighbours_n": wide[NEIGHBOURS].count(axis=1),
    })
    out["gap"] = out["azerbaijan"] - out["neighbour_median"]
    out["gap_pct"] = 100 * out["gap"] / out["neighbour_median"].abs()
    return out


def country_table(df):
    codes = ["NY.GDP.MKTP.CD", "NY.GDP.PCAP.CD", "NY.GDP.MKTP.KD.ZG"]
    t = (df[(df["year"] == YEAR) & df["indicator_code"].isin(codes)]
         .pivot(index="country_name", columns="indicator_code", values="value"))
    t = t[codes]
    t.columns = ["gdp_usd_bn", "gdp_per_capita_usd", "gdp_growth_pct"]
    t["gdp_usd_bn"] /= 1e9
    return t.sort_values("gdp_per_capita_usd", ascending=False)


def style(ax):
    for side in ["top", "right", "left"]:
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#d0d0d0")
    ax.tick_params(length=0, colors=MUTED)


def chart_gaps(gaps, codes):
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    for ax, code in zip(axes, codes):
        d = gaps.loc[code]
        ax.axhline(0, color="#d0d0d0", lw=1)
        ax.plot(d.index, d["neighbour_median"], color=GREY, lw=2,
                label="Median of 4 neighbours")
        ax.plot(d.index, d["azerbaijan"], color=BLUE, lw=2, label="Azerbaijan")
        unit = "annual %" if code == "NY.GDP.MKTP.KD.ZG" else "% of GDP"
        ax.set_title(f"{MACRO[code]}\n({unit})", loc="left", fontsize=11, color=INK)
        ax.grid(axis="y", color="#ececec")
        ax.set_axisbelow(True)
        ax.set_xticks([1995, 2005, 2015, 2025])
        style(ax)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles[::-1], labels[::-1], loc="upper left",
               bbox_to_anchor=(0.008, 0.92), ncol=2, frameon=False)
    fig.suptitle("Azerbaijan lost its investment and growth lead, but is still far more industrial",
                 x=0.012, ha="left", fontsize=14, fontweight="bold", color=INK)
    fig.text(0.012, 0.01, "Source: World Bank Open Data, CC BY 4.0", fontsize=8.5, color=MUTED)
    fig.tight_layout(rect=(0, 0.03, 1, 0.87))
    fig.savefig(HERE / "charts" / "three_biggest_gaps.png", dpi=150)
    plt.close(fig)


def chart_countries(table):
    t = table.sort_values("gdp_per_capita_usd")
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.barh(t.index, t["gdp_per_capita_usd"], height=0.55,
            color=[BLUE if c == "Azerbaijan" else "#c4c4c4" for c in t.index])
    for i, v in enumerate(t["gdp_per_capita_usd"]):
        ax.text(v + 150, i, f"${v:,.0f}", va="center", color=INK)
    ax.set_title(f"GDP per capita, {YEAR} (current US$)", loc="left",
                 fontsize=13, fontweight="bold", color=INK)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    style(ax)
    fig.text(0.012, 0.01, "Source: World Bank Open Data, CC BY 4.0", fontsize=8.5, color=MUTED)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(HERE / "charts" / "gdp_per_capita.png", dpi=150)
    plt.close(fig)


def main():
    df = load()
    gaps = add_gap(df)

    table = country_table(df)
    table.round(2).to_csv(HERE / "output" / "country_comparison_2023.csv")

    ranking = gaps.xs(YEAR, level="year").loc[list(MACRO)]
    ranking.insert(0, "indicator", pd.Series(MACRO))
    ranking = ranking.sort_values("gap_pct", key=abs, ascending=False)
    ranking.round(2).to_csv(HERE / "output" / "gap_ranking_2023.csv")
    top3 = list(ranking.index[:3])

    trend = gaps.loc[top3].round(2)
    trend.to_csv(HERE / "output" / "top3_gap_by_year.csv")

    missing = (df[df["value"].isna()]
               .groupby(["indicator_name", "country_name"]).size()
               .unstack(fill_value=0))
    missing["total"] = missing.sum(axis=1)
    missing.sort_values("total", ascending=False).to_csv(
        HERE / "output" / "missing_values.csv")

    chart_gaps(gaps, top3)
    chart_countries(table)

    print(table.round(2), "\n")
    print(ranking.round(2).to_string(), "\n")
    print("Missing values:", int(df["value"].isna().sum()), "of", len(df))


if __name__ == "__main__":
    main()
