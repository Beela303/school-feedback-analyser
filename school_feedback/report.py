"""Create a PNG visual summary from analysed school feedback."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from .analysis import analyse_feedback


def create_visual_report(frame: pd.DataFrame, output_path: str = "reports/feedback_report.png") -> str:
    summary = analyse_feedback(frame)
    themes = summary["themes"]
    labels = [row["theme"] for row in themes]
    counts = [row["count"] for row in themes]

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.barh(labels[::-1], counts[::-1])
    ax.set_title("School Feedback: Keyword Theme Frequency")
    ax.set_xlabel("Number of comments mentioning theme")
    ax.set_ylabel("Theme")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(destination, dpi=160)
    plt.close(fig)
    return str(destination)
