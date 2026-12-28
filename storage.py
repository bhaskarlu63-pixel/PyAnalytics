
# storage.py

import csv
import json
from pathlib import Path

from tracker import Expense


# CSV file location
DATA_FILE = Path(__file__).parent / "data" / "expenses.csv"


# 1. Load expenses from CSV
def load_expenses(path=DATA_FILE):

    expenses = []
    skipped_rows = 0

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            required_fields = {
                "date", "category", "description", "amount"
            }

            if not reader.fieldnames or not required_fields.issubset(
                set(reader.fieldnames)
            ):
                print("Error: CSV has missing or incorrect headers.")
                return expenses, 0

            for row in reader:

                try:
                    # Skip completely blank rows
                    if not row or all(
                        not str(value or "").strip()
                        for value in row.values()
                    ):
                        skipped_rows += 1
                        continue

                    date = (row.get("date") or "").strip()
                    category = (row.get("category") or "").strip()
                    description = (
                        row.get("description") or ""
                    ).strip()
                    amount_text = (row.get("amount") or "").strip()

                    # Validate fields
                    if not date or not category or not description:
                        skipped_rows += 1
                        continue

                    amount = float(amount_text)

                    if amount <= 0:
                        skipped_rows += 1
                        continue

                    expense = Expense(
                        date, category, description, amount
                    )

                    expenses.append(expense)

                except (ValueError, TypeError):
                    skipped_rows += 1

    except FileNotFoundError:
        print("Error: Expenses CSV file not found.")

    print(f"Valid expenses loaded: {len(expenses)}")
    print(f"Rows skipped: {skipped_rows}")

    return expenses, skipped_rows


# 2. Save a new expense to CSV
def save_expense(expense, path=DATA_FILE):

    path.parent.mkdir(parents=True, exist_ok=True)

    file_exists = path.exists()
    write_header = (
        not file_exists or path.stat().st_size == 0
    )

    with open(path, "a", newline="", encoding="utf-8") as file:

        fieldnames = [
            "date", "category", "description", "amount"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if write_header:
            writer.writeheader()

        writer.writerow({
            "date": expense.date,
            "category": expense.category,
            "description": expense.description,
            "amount": expense.amount
        })


# 3. Export category totals to JSON
def export_report(tracker, path=None):

    if path is None:
        path = Path(__file__).parent / "report.json"

    report = tracker.totals_by_category()

    with open(path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Report exported successfully to {path}")
