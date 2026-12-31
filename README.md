# PyAnalytics – SQLite Expense Tracker

PyAnalytics is a Python-based expense tracking and reporting application. It uses SQLite for persistent data storage and argparse for command-line operations.

## Week 3 Features

- SQLite database integration using Python's built-in `sqlite3` module.
- Automatic database and table creation.
- Add and retrieve expenses using SQL queries.
- Category-wise expense summaries using `GROUP BY`.
- Import existing CSV data into SQLite.
- Duplicate prevention using database constraints.
- Monthly expense filtering.
- Command-line interface using `argparse`.
- Error handling for missing files and invalid input.
- Parameterised SQL queries using `?` placeholders.

## Project Structure

```text
PyAnalytics/
├── data/
│   └── expenses.csv
├── db.py
├── expenses.db
├── main.py
├── tracker.py
├── storage.py
├── README.md
└── .gitignore
```

## Technologies Used

- Python 3
- SQLite
- SQL
- argparse
- CSV
- Git and GitHub
- PyCharm

## How to Run

### Import CSV data

```bash
python main.py import data/expenses.csv
```

### Display category-wise summary

```bash
python main.py summary
```

### Display monthly summary

```bash
python main.py summary --month 2025-03
```

### Add a new expense

```bash
python main.py add 2025-04-29 Food "Lunch" 200
```

### Display help

```bash
python main.py --help
```

## Author

Bhaskar LU