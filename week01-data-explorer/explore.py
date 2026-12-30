import argparse
from pathlib import Path

# Creating and saving charts.
import matplotlib.pyplot as plt

# Imports the data-analysis library.
import pandas as pd

# Creating statistical visualisations.
import seaborn as sns


def load_data(file_path: Path) -> pd.DataFrame:
    """Load a CSV dataset."""
    # Loads CSV data into a Pandas DataFrame.
    return pd.read_csv(file_path)


def display_summary(df: pd.DataFrame) -> None:
    """Display basic dataset information."""
    print("=== NASA DATA EXPLORER ===")

    print("\nRow count:")
    # Counts the rows.
    print(len(df))

    print("\nMissing values:")
    # Counts missing values in each column.
    print(df.isna().sum())

    print("\nColumn types:")
    # Identifies column data types.
    print(df.dtypes)

    print("\nSummary statistics:")
    # Calculates descriptive statistics.
    print(df.describe(include="all").to_string())


def save_charts(
    df: pd.DataFrame,
    output_dir: Path = Path("outputs"),
) -> None:
    """Generate and save three dataset visualisations."""

    # A non-interactive backend for saving charts.
    # Agg generates images without opening windows.
    # TkAgg displays interactive graphical windows.
    plt.switch_backend("Agg")
    # mkdir(): Automatically creates the output folder.
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # select_dtypes(): Automatically detects numerical columns.
    # Avoids hard-coded column names and supports different CSV datasets.
    numeric = df.select_dtypes("number")

    # Remove infinite values and entirely missing numerical columns.
    numeric = numeric.replace(
        [float("inf"), float("-inf")], float("nan")
    ).dropna(axis=1, how="all")

    # Exclude identifier columns when other numerical features exist.
    if "id" in numeric.columns and len(numeric.columns) > 1:
        numeric = numeric.drop(columns="id")

    # Chart 1: Distribution
    fig, ax = plt.subplots(figsize=(10, 6))

    if not numeric.empty:
        # Preserve the NASA velocity chart when available.
        if "relative_velocity" in numeric.columns:
            column = "relative_velocity"
            title = "Near-Earth Object Velocity Distribution"
            label = "Relative Velocity"
        else:
            # Select the first available numerical column.
            column = numeric.columns[0]
            title = f"Distribution of {column}"
            label = column

        ax.hist(
            numeric[column].dropna(),
            bins=40,
            color="#2563eb",
            edgecolor="white",
        )

        ax.set_title(title)
        ax.set_xlabel(label)
        ax.set_ylabel("Number of Records")

    else:
        ax.text(
            0.5, 0.5,
            "No numerical data available",
            ha="center",
            va="center",
            transform=ax.transAxes,
        )
        ax.set_axis_off()

    fig.tight_layout()
    fig.savefig(output_dir / "distribution.png", dpi=300)
    plt.close(fig)

    # Chart 2: Dynamic correlation heatmap
    # corr(): Calculates correlations between numerical features.
    correlation = numeric.corr()

    fig, ax = plt.subplots(figsize=(10, 8))

    if not correlation.empty and correlation.notna().any().any():
        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm",
            fmt=".2f",
            vmin=-1,
            vmax=1,
            ax=ax,
        )

        if "relative_velocity" in numeric.columns:
            ax.set_title("Near-Earth Object Correlation Heatmap")
        else:
            ax.set_title("Numerical Feature Correlation Heatmap")

    else:
        ax.text(
            0.5, 0.5,
            "Insufficient numerical data for correlation",
            ha="center",
            va="center",
            transform=ax.transAxes,
        )
        ax.set_axis_off()

    fig.tight_layout()
    # savefig(): Saves the chart as an image.
    # dpi=300: Saves a high-resolution image.
    fig.savefig(output_dir / "correlation.png", dpi=300)
    
    # plt.close(): Releases memory after generating each chart.
    plt.close(fig)

    # Chart 3: Hazard classification or missing values
    fig, ax = plt.subplots(figsize=(8, 6))

    if (
        "hazardous" in df.columns
        and pd.api.types.is_bool_dtype(df["hazardous"])
    ):
        # Preserve the original NASA hazard classification chart.
        counts = df["hazardous"].value_counts().reindex(
            [False, True], fill_value=0
        )

        bars = ax.bar(
            ["Non-hazardous", "Potentially hazardous"],
            counts.values,
            color=["#2563eb", "#fe0002"],
        )

        ax.bar_label(bars, padding=4)
        ax.set_title("Near-Earth Object Hazard Classification")
        ax.set_ylabel("Number of Records")
        filename = "hazardous.png"

    else:
        # Fallback chart for other datasets.
        missing = df.isna().sum()

        bars = ax.bar(
            missing.index.astype(str),
            missing.values,
            color="#2563eb",
        )

        ax.bar_label(bars, padding=4)
        ax.set_title("Missing Values by Column")
        ax.set_ylabel("Number of Missing Values")
        ax.tick_params(axis="x", labelrotation=45)
        filename = "missing_values.png"

    ax.margins(y=0.1)
    fig.tight_layout()
    fig.savefig(output_dir / filename, dpi=300)
    plt.close(fig)

    print(f"\nThree charts saved to {output_dir}")


def main() -> None:
    # Allows users to provide a filename through the terminal.
    parser = argparse.ArgumentParser(description="Explore a CSV dataset")
    # path: Helps Python handle filesystem paths.
    parser.add_argument("file", type=Path, help="Path to the CSV file")
    args = parser.parse_args()

    df = load_data(args.file)
    display_summary(df)
    save_charts(df)


if __name__ == "__main__":
    # Coordinates the program's execution.
    main()
