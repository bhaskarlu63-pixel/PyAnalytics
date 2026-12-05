
import csv
from pathlib import Path


# CSV file location
DATA_FILE = Path(__file__).parent / "data" / "expenses.csv"


# 1. Load expenses from CSV file
def load_expenses(path):
    expenses = []

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    except FileNotFoundError:
        print("Error: Expenses CSV file not found.")

    return expenses


# 2. Calculate total spending
def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# 3. Calculate category-wise totals
def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


# 4. Find the biggest expense
def biggest_expense(expenses):
    if not expenses:
        return None

    return max(expenses, key=lambda expense: expense["amount"])


# 5. Display all expenses
def show_all_expenses(expenses):
    if not expenses:
        print("No expenses available.")
        return

    print("\n" + "-" * 75)
    print(f"{'DATE':<12} {'CATEGORY':<15} {'DESCRIPTION':<30} {'AMOUNT':>10}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<15} "
            f"{expense['description']:<30} "
            f"{expense['amount']:>10.2f}"
        )

    print("-" * 75)
    print(f"{'TOTAL':<62} {total_spent(expenses):>10.2f}")


# 6. Display category-wise totals
def show_category_totals(expenses):
    totals = totals_by_category(expenses)

    print("\n========== CATEGORY TOTALS ==========")

    for category, amount in sorted(totals.items()):
        print(f"{category:<20} {amount:>10.2f}")

    print("-" * 32)
    print(f"{'Overall Total':<20} {sum(totals.values()):>10.2f}")


# 7. Display biggest expense
def show_biggest_expense(expenses):
    expense = biggest_expense(expenses)

    if expense is None:
        print("No expenses available.")
        return

    print("\n========== BIGGEST EXPENSE ==========")
    print("Date       :", expense["date"])
    print("Category   :", expense["category"])
    print("Description:", expense["description"])
    print("Amount     :", f"{expense['amount']:.2f}")


# 8. Monthly expense totals (Stretch Goal)
def show_monthly_totals(expenses):
    monthly_totals = {}

    for expense in expenses:
        month = expense["date"][:7]
        monthly_totals[month] = (
            monthly_totals.get(month, 0) + expense["amount"]
        )

    print("\n========== MONTHLY TOTALS ==========")

    for month, amount in sorted(monthly_totals.items()):
        print(f"{month:<15} {amount:>10.2f}")


# 9. Main menu
def main():
    expenses = load_expenses(DATA_FILE)

    if not expenses:
        print("No valid expense records found.")
        return

    while True:
        print("\n========== PyAnalytics ==========")
        print("1. Show all expenses")
        print("2. Totals by category")
        print("3. Biggest expense")
        print("4. Total spending")
        print("5. Monthly totals")
        print("6. Quit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            show_all_expenses(expenses)

        elif choice == "2":
            show_category_totals(expenses)

        elif choice == "3":
            show_biggest_expense(expenses)

        elif choice == "4":
            print(
                f"\nTotal Spending: "
                f"{total_spent(expenses):.2f}"
            )

        elif choice == "5":
            show_monthly_totals(expenses)

        elif choice == "6":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice. Please try again.")


# Program execution
if __name__ == "__main__":
    main()
