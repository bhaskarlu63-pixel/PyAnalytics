# PyAnalytics – Python Expense Tracker

PyAnalytics is a menu-driven expense tracking application built using Python. It helps users manage expenses, analyze spending, search transactions, and export reports.

## Week 2 Features

- Object-oriented programming using `Expense` and `ExpenseTracker` classes.
- Modular code organization using `tracker.py`, `storage.py`, and `main.py`.
- CSV data loading and cleaning.
- Handles invalid amounts, blank fields, and extra spaces.
- Displays all expenses.
- Calculates category-wise totals.
- Finds the biggest expense.
- Calculates total and monthly spending.
- Adds new expenses to the CSV file.
- Searches expenses by description (case-insensitive).
- Exports category-wise totals to `report.json`.

## Project Structure

```text
PyAnalytics/
├── data/
│   ├── expenses.csv
│   └── expenses_backup.csv
├── main.py
├── tracker.py
├── storage.py
├── report.json
├── README.md
└── .gitignore
```

## Technologies Used

- Python 3
- CSV
- JSON
- Object-Oriented Programming
- PyCharm

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Run:

```bash
python main.py
```

## Author

Bhaskar LU