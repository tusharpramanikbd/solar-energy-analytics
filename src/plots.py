#!/usr/bin/env python3

from pathlib import Path
import seaborn as sns
import matplotlib.pyplot as plt

# Visualize monthly solar irradiation in Vaasa for descriptive analysis.
def plot_monthly_irradiation(monthly_df):
    months = [
        "Jan", "Feb", "Mar", "Apr", "May", "Jun",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    plt.figure(figsize=(10, 5))

    plt.bar(
        months,
        monthly_df["total_irradiation_kwh_m2"]
    )

    plt.title("Monthly Solar Irradiation in Vaasa (2024)")
    plt.xlabel("Month")
    plt.ylabel("Total Solar Irradiation (kWh/m²)")

    plt.tight_layout()

    output_dir = Path(__file__).resolve().parent.parent / "charts"
    output_dir.mkdir(exist_ok=True)

    plt.savefig(
        output_dir / "descriptive_monthly_solar_irradiation_2024.png",
        dpi=200
    )

    plt.close()

# Compare actual and predicted solar irradiation for predictive analysis.
def plot_solar_predictions(prediction_df):
    plt.figure(figsize=(12, 5))

    plt.plot(
        prediction_df["date"],
        prediction_df["solar_irradiation_kwh_m2_day"],
        label="Actual",
        alpha=0.6
    )

    plt.plot(
        prediction_df["date"],
        prediction_df["predicted_irradiation_kwh_m2_day"],
        label="Predicted (7-Day Moving Average)"
    )

    plt.title("Actual vs Predicted Solar Irradiation in Vaasa (2024)")
    plt.xlabel("Date")
    plt.ylabel("Daily Solar Irradiation (kWh/m²/day)")
    plt.legend()

    plt.tight_layout()

    output_dir = Path(__file__).resolve().parent.parent / "charts"
    output_dir.mkdir(exist_ok=True)

    plt.savefig(
        output_dir / "predictive_solar_irradiation_2024.png",
        dpi=200
    )

    plt.close()

# Visualize the three KPIs: solar irradiation, sunshine duration, and cloud cover.
def plot_monthly_kpis(monthly_df):
    output_dir = Path(__file__).resolve().parent.parent / "charts"
    output_dir.mkdir(exist_ok=True)

    sns.set_theme(style="whitegrid")

    # KPI 1: Average Daily Solar Irradiation
    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
        data=monthly_df,
        x="month",
        y="avg_solar_irradiation",
        ax=ax
    )

    ax.set_title("Monthly Average Daily Solar Irradiation - Vaasa 2024")
    ax.set_xlabel("Month")
    ax.set_ylabel("Average Irradiation (kWh/m²/day)")

    fig.tight_layout()
    fig.savefig(output_dir / "kpi_avg_daily_irradiation.png", dpi=200)
    plt.close(fig)

    # KPI 2: Average Daily Sunshine Duration
    fig, ax = plt.subplots(figsize=(10, 5))

    sns.lineplot(
        data=monthly_df,
        x="month",
        y="avg_sunshine_hours",
        marker="o",
        sort=False,
        ax=ax
    )

    ax.set_title("Monthly Average Sunshine Duration - Vaasa 2024")
    ax.set_xlabel("Month")
    ax.set_ylabel("Average Sunshine (hours/day)")

    fig.tight_layout()
    fig.savefig(output_dir / "kpi_avg_sunshine_hours.png", dpi=200)
    plt.close(fig)

    # KPI 3: Average Cloud Cover
    fig, ax = plt.subplots(figsize=(10, 5))

    sns.lineplot(
        data=monthly_df,
        x="month",
        y="avg_cloud_cover",
        marker="o",
        sort=False,
        ax=ax
    )

    ax.set_title("Monthly Average Cloud Cover - Vaasa 2024")
    ax.set_xlabel("Month")
    ax.set_ylabel("Average Cloud Cover (%)")
    ax.set_ylim(0, 100)

    fig.tight_layout()
    fig.savefig(output_dir / "kpi_avg_cloud_cover.png", dpi=200)
    plt.close(fig)

# Visualize Finland's annual solar electricity generation trend from 2020 to 2024.
def plot_solar_generation_trend(national_df):
    fig, ax = plt.subplots(figsize=(10, 5))

    sns.lineplot(
        data=national_df,
        x="year",
        y="solar_generation_gwh",
        marker="o",
        ax=ax
    )

    ax.set_title("Solar Electricity Generation Trend in Finland (2020–2024)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Solar Electricity Generation (GWh)")
    ax.set_xticks(national_df["year"])
    ax.set_ylim(bottom=0)

    fig.tight_layout()

    output_dir = Path(__file__).resolve().parent.parent / "charts"
    output_dir.mkdir(exist_ok=True)

    fig.savefig(output_dir / "trend_finland_solar_generation_2020_2024.png", dpi=200)
    plt.close(fig)

# Visualize the relationship between cloud cover and solar irradiation.
def plot_cloud_irradiation_correlation(df, correlation):
    fig, ax = plt.subplots(figsize=(10, 5))

    sns.regplot(
        data=df,
        x="cloud_cover_mean_pct",
        y="solar_irradiation_kwh_m2_day",
        scatter_kws={"alpha": 0.5},
        ax=ax
    )

    ax.set_title("Cloud Cover vs Solar Irradiation - Vaasa 2024")
    ax.set_xlabel("Average Daily Cloud Cover (%)")
    ax.set_ylabel("Daily Solar Irradiation (kWh/m²/day)")

    ax.text(
        0.97, 0.95,
        f"Pearson Correlation: {correlation:.4f}",
        transform=ax.transAxes,
        ha="right",
        va="top"
    )

    fig.tight_layout()

    output_dir = Path(__file__).resolve().parent.parent / "charts"
    output_dir.mkdir(exist_ok=True)

    fig.savefig(output_dir / "correlation_cloud_cover_solar_irradiation_2024.png", dpi=200)
    plt.close(fig)

# Compare the solar PV electricity generation shares of Finland and Belgium.
def plot_pv_benchmark(benchmark_df):
    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=benchmark_df,
        x="country",
        y="pv_share_pct",
        ax=ax
    )

    ax.set_title("Solar PV Share of Electricity Generation (2024)")
    ax.set_xlabel("Country")
    ax.set_ylabel("Solar PV Share (%)")
    ax.set_ylim(bottom=0)

    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f%%", padding=3)

    fig.tight_layout()

    output_dir = Path(__file__).resolve().parent.parent / "charts"
    output_dir.mkdir(exist_ok=True)

    fig.savefig(output_dir / "benchmarking_finland_belgium_pv_share_2024.png", dpi=200)
    plt.close(fig)

