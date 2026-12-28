
# main.py

from tracker import Expense, ExpenseTracker
from storage import load_expenses, save_expense, export_report


# Display all expenses
def show_all_expenses(tracker):

    if not tracker.expenses:
        print("\nNo expenses available.")
        return

    print("\n" + "-" * 75)
    print(f"{'DATE':<12} {'CATEGORY':<15} {'DESCRIPTION':<30} {'AMOUNT':>10}")
    print("-" * 75)

    for expense in tracker.expenses:
        print(expense)

    print("-" * 75)
    print(f"{'TOTAL':<62} {tracker.total_spent():>10.2f}")


# Display category totals
def show_category_totals(tracker):

    totals = tracker.totals_by_category()

    print("\n========== CATEGORY TOTALS ==========")

    if not totals:
        print("No category totals available.")
        return

    for category, amount in sorted(totals.items()):
        print(f"{category:<20} {amount:>10.2f}")

    print("-" * 32)
    print(f"{'Overall Total':<20} {sum(totals.values()):>10.2f}")


# Display biggest expense
def show_biggest_expense(tracker):

    expense = tracker.biggest_expense()

    if expense is None:
        print("No expenses available.")
        return

    print("\n========== BIGGEST EXPENSE ==========")
    print(expense)


# Display monthly totals
def show_monthly_totals(tracker):

    monthly = tracker.monthly_totals()

    print("\n========== MONTHLY TOTALS ==========")

    if not monthly:
        print("No monthly data available.")
        return

    for month, amount in sorted(monthly.items()):
        print(f"{month:<15} {amount:>10.2f}")


# Add a new expense
def add_new_expense(tracker):

    print("\n========== ADD EXPENSE ==========")

    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category: ").strip()
    description = input("Enter description: ").strip()

    if not date or not category or not description:
        print("Error: All fields are required.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    expense = Expense(date, category, description, amount)

    save_expense(expense)
    tracker.add_expense(expense)

    print("Expense added successfully!")


# Search expenses
def search_expenses(tracker):

    keyword = input("\nEnter description keyword: ").strip()

    if not keyword:
        print("Please enter a search keyword.")
        return

    results = tracker.search_expenses(keyword)

    print("\n========== SEARCH RESULTS ==========")

    if not results:
        print("No matching expenses found.")
        return

    for expense in results:
        print(expense)

    print(f"\nMatches found: {len(results)}")


# Main application
def main():

    expenses, skipped = load_expenses()
    tracker = ExpenseTracker(expenses)

    print(f"\nWelcome to PyAnalytics!")
    print(f"Skipped invalid rows: {skipped}")

    while True:

        print("\n========== PyAnalytics ==========")
        print("1. Show all expenses")
        print("2. Totals by category")
        print("3. Biggest expense")
        print("4. Total spending")
        print("5. Monthly totals")
        print("6. Add expense")
        print("7. Search expense")
        print("8. Export JSON report")
        print("9. Quit")

        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "1":
            show_all_expenses(tracker)

        elif choice == "2":
            show_category_totals(tracker)

        elif choice == "3":
            show_biggest_expense(tracker)

        elif choice == "4":
            print(f"\nTotal Spending: {tracker.total_spent():.2f}")

        elif choice == "5":
            show_monthly_totals(tracker)

        elif choice == "6":
            add_new_expense(tracker)

        elif choice == "7":
            search_expenses(tracker)

        elif choice == "8":
            export_report(tracker)

        elif choice == "9":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice. Please enter 1-9.")


if __name__ == "__main__":
    main()
