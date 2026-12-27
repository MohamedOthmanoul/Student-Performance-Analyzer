"""Unit tests for the student analyzer."""

import tempfile
import unittest
from pathlib import Path

from student_analyzer import analyze_students, load_students, Student


class TestStudentAnalyzer(unittest.TestCase):

    def test_analysis_calculates_correct_statistics(self):
        students = [
            Student("1", "Ali", 80),
            Student("2", "Mona", 40),
            Student("3", "Sara", 100),
        ]

        result = analyze_students(students, passing_grade=50)

        self.assertEqual(result.total_students, 3)
        self.assertAlmostEqual(result.average_grade, 220 / 3)
        self.assertEqual(result.passed, 2)
        self.assertEqual(result.failed, 1)
        self.assertEqual(result.top_student.name, "Sara")

    def test_custom_passing_grade(self):
        students = [
            Student("1", "Ali", 60),
            Student("2", "Mona", 70),
        ]

        result = analyze_students(students, passing_grade=65)

        self.assertEqual(result.passed, 1)
        self.assertEqual(result.failed, 1)

    def test_loader_skips_invalid_and_duplicate_rows(self):
        csv_content = (
            "student_id,name,grade\n"
            "1,Ali,80\n"
            "1,Other,90\n"
            "2,Mona,not-a-number\n"
            "3,Sara,120\n"
            "4,Omar,50\n"
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "students.csv"
            csv_path.write_text(csv_content, encoding="utf-8")

            students, skipped = load_students(csv_path)

        self.assertEqual(len(students), 2)
        self.assertEqual(skipped, 3)


if __name__ == "__main__":
    unittest.main()
