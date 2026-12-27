# Student Performance Analyzer

A small Python project that reads student grades from a CSV file, validates
the records, calculates class statistics, ranks students, and generates a
text report.

## Features
- Read student records from a CSV file.
- Validate required columns, names, IDs, and grades.
- Skip invalid records and duplicate student IDs.
- Calculate average, highest and lowest grades.
- Count passed and failed students.
- Calculate the class pass rate.
- Rank students from highest to lowest.
- Choose a custom passing grade.
- Save a readable report as a text file.
- Includes basic automated unit tests.

## Requirements
- Python 3.9 or newer
- No third-party packages are required.

## Run the program

From the project directory:

```bash
python main.py
```

Use a different passing grade:

```bash
python main.py --passing-grade 60
```

Use custom input and output files:

```bash
python main.py --input data/students.csv --output reports/my_report.txt
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## CSV format

The input file must include these column names:

```csv
student_id,name,grade
1001,Ahmed,92
1002,Mariam,85
```

Grades must be numeric values from 0 to 100. Student IDs must be unique.

## Project structure

```text
Student_Performance_Analyzer/
├── data/
│   └── students.csv
├── reports/
│   └── performance_report.txt
├── tests/
│   └── test_analyzer.py
├── main.py
├── student_analyzer.py
└── README.md
```

## Python concepts demonstrated
- Functions and modular programming
- Lists, sets, and dictionaries
- Loops and conditional statements
- CSV file handling
- Data validation
- Exception handling
- Sorting and basic statistics
- Dataclasses and type hints
- Command-line arguments
- Unit testing

## Portfolio note
This is a practical learning project that demonstrates selected Python skills.
It is not a professional certification and does not, by itself, establish
expert-level experience.
