"""Draw the sample chart used by the fpdf2 guides and the team exercise.

For maintainers only: participants do not need to run this. It reads
sample_data/bhp_prices.csv (BHP.AX daily prices for 2024) and writes
git_via_terminal/exercise_equity_research_with_git/assets/sample_chart.png.
The chart is made by this script from the course's own data file, so its
source is known and it can be redrawn. Run it from anywhere:

    python3 tools/make_sample_chart.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw to a file; no window is needed

import matplotlib.pyplot as plt
import pandas as pd

REPOSITORY = Path(__file__).resolve().parent.parent
SOURCE = REPOSITORY / "sample_data" / "bhp_prices.csv"
TARGET = REPOSITORY / "git_via_terminal" / "exercise_equity_research_with_git" / "assets" / "sample_chart.png"


def main():
    """Read the price file, draw the closing price and save the chart."""
    prices = pd.read_csv(SOURCE, index_col="Date", parse_dates=True)

    plt.figure(figsize=(8, 4.5))
    plt.plot(prices.index, prices["Close"])
    plt.title("BHP closing price, 2024 (sample chart)")
    plt.xlabel("Date")
    plt.ylabel("Price (AUD)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(TARGET, dpi=150)
    plt.close()
    print("Saved", TARGET.relative_to(REPOSITORY))


if __name__ == "__main__":
    main()
