"""Functions and data models for analyzing student performance."""

import csv
import math
from dataclasses import dataclass
from pathlib import Path


REQUIRED_COLUMNS = {"student_id", "name", "grade"}


@dataclass(frozen=True)
class Student:
    """Store one validated student record."""

    student_id: str
    name: str
    grade: float


@dataclass(frozen=True)
class AnalysisResults:
    """Store calculated class statistics and ranked student records."""

    ranked_students: list[Student]
    total_students: int
    average_grade: float
    highest_grade: float
    lowest_grade: float
    passed: int
    failed: int
    pass_rate: float
    top_student: Student
    passing_grade: float


def load_students(file_path: Path) -> tuple[list[Student], int]:
    """
    Read and validate students from a CSV file.

    Invalid rows and duplicate student IDs are skipped. The function returns
    both the valid student list and the number of skipped rows.
    """
    if not file_path.is_file():
        raise FileNotFoundError(f"Input file does not exist: {file_path}")

    students = []
    seen_ids = set()
    skipped_rows = 0

    with file_path.open("r", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)

        if not reader.fieldnames:
            raise ValueError("The CSV file is empty or has no header.")

        missing_columns = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(f"Missing required CSV columns: {missing}")

        for row_number, row in enumerate(reader, start=2):
            student_id = (row.get("student_id") or "").strip()
            name = (row.get("name") or "").strip()
            grade_text = (row.get("grade") or "").strip()

            try:
                grade = float(grade_text)
            except ValueError:
                print(f"Warning: row {row_number} skipped (grade is not numeric).")
                skipped_rows += 1
                continue

            if not student_id or not name:
                print(f"Warning: row {row_number} skipped (missing ID or name).")
                skipped_rows += 1
                continue

            if not math.isfinite(grade) or not 0 <= grade <= 100:
                print(f"Warning: row {row_number} skipped (grade must be 0-100).")
                skipped_rows += 1
                continue

            if student_id in seen_ids:
                print(f"Warning: row {row_number} skipped (duplicate student ID).")
                skipped_rows += 1
                continue

            seen_ids.add(student_id)
            students.append(
                Student(
                    student_id=student_id,
                    name=name,
                    grade=grade,
                )
            )

    if not students:
        raise ValueError("No valid student records were found in the CSV file.")

    return students, skipped_rows


def analyze_students(
    students: list[Student],
    passing_grade: float = 50.0,
) -> AnalysisResults:
    """Calculate class statistics and rank students from highest to lowest."""
    if not students:
        raise ValueError("Cannot analyze an empty student list.")

    if not 0 <= passing_grade <= 100:
        raise ValueError("Passing grade must be between 0 and 100.")

    ranked_students = sorted(
        students,
        key=lambda student: (-student.grade, student.name.lower()),
    )
    grades = [student.grade for student in students]
    passed = sum(student.grade >= passing_grade for student in students)
    total = len(students)

    return AnalysisResults(
        ranked_students=ranked_students,
        total_students=total,
        average_grade=sum(grades) / total,
        highest_grade=max(grades),
        lowest_grade=min(grades),
        passed=passed,
        failed=total - passed,
        pass_rate=(passed / total) * 100,
        top_student=ranked_students[0],
        passing_grade=passing_grade,
    )


def write_report(
    results: AnalysisResults,
    output_path: Path,
    skipped_rows: int = 0,
) -> None:
    """Write a readable summary and ranked results to a text file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as report:
        report.write("STUDENT PERFORMANCE REPORT\n")
        report.write("=" * 34 + "\n\n")
        report.write(f"Total students : {results.total_students}\n")
        report.write(f"Class average  : {results.average_grade:.2f}\n")
        report.write(f"Highest grade  : {results.highest_grade:.2f}\n")
        report.write(f"Lowest grade   : {results.lowest_grade:.2f}\n")
        report.write(f"Passed         : {results.passed}\n")
        report.write(f"Failed         : {results.failed}\n")
        report.write(f"Pass rate      : {results.pass_rate:.1f}%\n")
        report.write(f"Skipped rows   : {skipped_rows}\n")
        report.write(
            f"Top student    : {results.top_student.name} "
            f"({results.top_student.grade:.2f})\n\n"
        )

        report.write("STUDENT RANKING\n")
        report.write("-" * 48 + "\n")
        report.write(f"{'Rank':<6}{'ID':<14}{'Name':<20}{'Grade':>8}{'Result':>10}\n")
        report.write("-" * 58 + "\n")

        for rank, student in enumerate(results.ranked_students, start=1):
            status = "Pass" if student.grade >= results.passing_grade else "Fail"
            report.write(
                f"{rank:<6}{student.student_id:<14}"
                f"{student.name:<20}{student.grade:>8.2f}{status:>10}\n"
            )
