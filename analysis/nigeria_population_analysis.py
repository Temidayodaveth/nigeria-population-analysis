"""
Nigeria Population Analysis (1960-2025)
---------------------------------------
Analyses World Bank-style population data for Nigeria.

Expected input (optional): data/nigeria_population.csv with columns
    year, population, growth_rate_pct, working_age_share_pct
(one row per year, as exported from World Bank indicators
SP.POP.TOTL, SP.POP.GROW, SP.POP.1564.TO.ZS).

If the CSV is not present, the script falls back to the headline
figures documented in the project README and produces summary
charts from those stated figures only. It does not invent a
yearly series.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_CSV = ROOT / "data" / "nigeria_population.csv"
VISUALS = ROOT / "visuals"

# Headline figures from the project summary (World Bank data).
HEADLINE = {
    "period": (1960, 2025),
    "population_2025_millions": 237.5,
    "growth_multiple": 5.3,          # population grew 5.3x over the period
    "growth_rate_1980_pct": 3.12,
    "growth_rate_2025_pct": 2.06,
    "working_age_share_pct": 56.4,
}


def load_data() -> pd.DataFrame | None:
    """Load the World Bank-style CSV if the user has added one."""
    if not DATA_CSV.exists():
        return None
    df = pd.read_csv(DATA_CSV)
    expected = {"year", "population"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"{DATA_CSV} is missing columns: {sorted(missing)}")
    return df.sort_values("year").reset_index(drop=True)


def summarise(df: pd.DataFrame) -> None:
    first, last = df.iloc[0], df.iloc[-1]
    multiple = last["population"] / first["population"]
    print(f"Period: {int(first['year'])}-{int(last['year'])} ({len(df)} years)")
    print(f"Population: {first['population']:,.0f} -> {last['population']:,.0f}")
    print(f"Growth multiple: {multiple:.2f}x")
    if "growth_rate_pct" in df.columns:
        peak = df.loc[df["growth_rate_pct"].idxmax()]
        print(f"Peak growth: {peak['growth_rate_pct']:.2f}% in {int(peak['year'])}")
        print(f"Latest growth: {last['growth_rate_pct']:.2f}% in {int(last['year'])}")
    if "working_age_share_pct" in df.columns:
        print(f"Working-age share (latest): {last['working_age_share_pct']:.1f}%")


def chart_growth_rate_decline() -> Path:
    """Bar chart of the two stated growth-rate points (1980 vs 2025)."""
    years = [1980, 2025]
    rates = [HEADLINE["growth_rate_1980_pct"], HEADLINE["growth_rate_2025_pct"]]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar([str(y) for y in years], rates, color=["#b45309", "#0f766e"], width=0.45)
    ax.bar_label(bars, fmt="%.2f%%", padding=4, fontsize=12, fontweight="bold")
    ax.set_ylim(0, max(rates) * 1.25)
    ax.set_ylabel("Annual population growth (%)")
    ax.set_title("Nigeria population growth is slowing\n(stated figures: 1980 vs 2025)", fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    out = VISUALS / "growth_rate_decline.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    return out


def chart_population_scale() -> Path:
    """Illustrative scale chart from the stated 5.3x / 237.5M figures.

    The 1960 bar is derived arithmetically (237.5 / 5.3) and labelled
    as implied, so no yearly data is fabricated.
    """
    pop_2025 = HEADLINE["population_2025_millions"]
    pop_1960_implied = pop_2025 / HEADLINE["growth_multiple"]
    labels = ["1960\n(implied by 5.3x)", "2025"]
    values = [pop_1960_implied, pop_2025]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(labels, values, color=["#64748b", "#0f766e"], width=0.45)
    ax.bar_label(bars, fmt="%.1fM", padding=4, fontsize=12, fontweight="bold")
    ax.set_ylim(0, pop_2025 * 1.2)
    ax.set_ylabel("Population (millions)")
    ax.set_title("Nigeria population grew 5.3x to 237.5 million (1960-2025)\nIllustrative, from stated headline figures", fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    out = VISUALS / "population_scale.png"
    fig.savefig(out, dpi=200)
    plt.close(fig)
    return out


def main() -> None:
    VISUALS.mkdir(parents=True, exist_ok=True)
    df = load_data()
    if df is not None:
        summarise(df)
    else:
        print("No data/nigeria_population.csv found.")
        print("Using headline figures from README (no yearly data invented):")
        for key, value in HEADLINE.items():
            print(f"  {key}: {value}")
    for chart in (chart_growth_rate_decline, chart_population_scale):
        print(f"Wrote {chart()}")


if __name__ == "__main__":
    main()
