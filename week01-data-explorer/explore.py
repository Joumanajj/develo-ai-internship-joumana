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
    # Matplotlib backend: Agg Generates images without opening windows.
    # Matplotlib backend: TkAgg Displays interactive graphical windows.
    plt.switch_backend("Agg")

    # mkdir(): Automatically creates the output folder.
    output_dir.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # Chart 1: Velocity distribution
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.hist(
        df["relative_velocity"].dropna(),
        bins=40,
        color="#2563eb",
        edgecolor="white",
    )

    ax.set_title("Near-Earth Object Velocity Distribution")
    ax.set_xlabel("Relative Velocity")
    ax.set_ylabel("Number of Records")

    fig.tight_layout()
    fig.savefig(output_dir / "distribution.png", dpi=300)
    plt.close(fig)

    # Chart 2: Correlation heatmap
    columns = [
        "est_diameter_min",
        "est_diameter_max",
        "relative_velocity",
        "miss_distance",
        "absolute_magnitude",
    ]

    # corr(): Calculates correlations between features.
    correlation = df[columns].corr()

    fig, ax = plt.subplots(figsize=(10, 8))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        vmin=-1,
        vmax=1,
        ax=ax,
    )

    ax.set_title("Near-Earth Object Correlation Heatmap")

    fig.tight_layout()
    fig.savefig(output_dir / "correlation.png", dpi=300)
    plt.close(fig)

    # Chart 3: Hazard classification
    counts = df["hazardous"].value_counts().reindex([False, True], fill_value=0)

    fig, ax = plt.subplots(figsize=(8, 6))

    bars = ax.bar(
        ["Non-hazardous", "Potentially hazardous"],
        counts.values,
        color=["#2563eb", "#fe0002"],
    )

    ax.bar_label(bars, padding=4)
    ax.set_title("Near-Earth Object Hazard Classification")
    ax.set_ylabel("Number of Records")
    ax.margins(y=0.1)

    fig.tight_layout()
    # savefig(): Saves the chart as an image.
    # dpi=300: Saves a high-resolution image.
    fig.savefig(output_dir / "hazardous.png", dpi=300)
    # plt.close(): Releases memory after generating each chart.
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
