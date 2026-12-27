"""Command-line entry point for the Student Performance Analyzer."""

import argparse
from pathlib import Path

from student_analyzer import (
    analyze_students,
    load_students,
    write_report,
)


PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT = PROJECT_DIR / "data" / "students.csv"
DEFAULT_OUTPUT = PROJECT_DIR / "reports" / "performance_report.txt"


def parse_arguments():
    """Read optional paths and the passing grade from the command line."""
    parser = argparse.ArgumentParser(
        description="Analyze student grades from a CSV file."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_INPUT,
        help="Path to the input CSV file.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Path where the text report will be saved.",
    )
    parser.add_argument(
        "--passing-grade",
        type=float,
        default=50.0,
        help="Minimum grade required to pass (default: 50).",
    )
    return parser.parse_args()


def main():
    """Run the complete analysis workflow."""
    args = parse_arguments()

    if not 0 <= args.passing_grade <= 100:
        print("Error: passing grade must be between 0 and 100.")
        return 1

    try:
        students, skipped_rows = load_students(args.input)
        results = analyze_students(students, args.passing_grade)
        write_report(results, args.output, skipped_rows)

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}")
        return 1

    print("\nSTUDENT PERFORMANCE ANALYZER")
    print("=" * 32)
    print(f"Students analyzed : {results.total_students}")
    print(f"Class average     : {results.average_grade:.2f}")
    print(f"Passed            : {results.passed}")
    print(f"Failed            : {results.failed}")
    print(f"Pass rate         : {results.pass_rate:.1f}%")
    print(f"Top student       : {results.top_student.name}")
    print(f"Skipped rows      : {skipped_rows}")
    print(f"\nReport saved to: {args.output.resolve()}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
