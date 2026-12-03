"""Command-line entry point."""
import argparse
import json

from .analysis import analyse_feedback, load_feedback, top_terms
from .report import create_visual_report


def main():
    parser = argparse.ArgumentParser(description="Analyse school survey feedback.")
    parser.add_argument("csv", help="Path to the survey CSV file.")
    parser.add_argument("--report", default="reports/feedback_report.png", help="PNG report output path.")
    args = parser.parse_args()

    frame = load_feedback(args.csv)
    result = analyse_feedback(frame)
    result["top_terms"] = top_terms(frame)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"\nVisual report saved to: {create_visual_report(frame, args.report)}")


if __name__ == "__main__":
    main()
