
import argparse
import sys
from pathlib import Path

from db import import_csv
from tracker import Expense, ExpenseTracker


def handle_import(args):
    try:
        imported, skipped = import_csv(args.path)
        print(f"Expenses imported: {imported}")
        print(f"Rows skipped or duplicated: {skipped}")

    except (FileNotFoundError, OSError) as error:
        print(f"Error: {error}")
        sys.exit(1)


def handle_summary(args):
    tracker = ExpenseTracker()

    try:
        totals = tracker.totals_by_category(args.month)

        if not totals:
            print("No expenses found.")
            return

        print("\nExpense Summary")
        print("-" * 40)

        for category, total in totals:
            print(f"{category:<20} ₹{total:.2f}")

        print("-" * 40)

    except Exception as error:
        print(f"Database error: {error}")
        sys.exit(1)


def handle_add(args):
    try:
        amount = float(args.amount)

        if amount <= 0:
            print("Error: Amount must be greater than zero.")
            sys.exit(1)

        expense = Expense(
            args.date,
            args.category,
            args.description,
            amount
        )

        tracker = ExpenseTracker()

        if tracker.add_expense(expense):
            print("Expense added successfully!")
        else:
            print("This expense already exists.")

    except ValueError:
        print("Error: Please enter a valid amount.")
        sys.exit(1)

    except Exception as error:
        print(f"Database error: {error}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="PyAnalytics - SQLite Expense Tracker"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Import command
    import_parser = subparsers.add_parser(
        "import",
        help="Import expenses from CSV"
    )

    import_parser.add_argument("path")
    import_parser.set_defaults(func=handle_import)

    # Summary command
    summary_parser = subparsers.add_parser(
        "summary",
        help="Show category-wise expense totals"
    )

    summary_parser.add_argument(
        "--month",
        help="Filter expenses by month (YYYY-MM)"
    )

    summary_parser.set_defaults(func=handle_summary)

    # Add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    add_parser.add_argument("date")
    add_parser.add_argument("category")
    add_parser.add_argument("description")
    add_parser.add_argument("amount", type=float)

    add_parser.set_defaults(func=handle_add)

    args = parser.parse_args()

    try:
        args.func(args)
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


if __name__ == "__main__":
    main()
