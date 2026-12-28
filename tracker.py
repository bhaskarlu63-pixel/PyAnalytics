
# tracker.py

# 1. Expense class
class Expense:

    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return (
            f"{self.date:<12} "
            f"{self.category:<15} "
            f"{self.description:<30} "
            f"{self.amount:>10.2f}"
        )


# 2. ExpenseTracker class
class ExpenseTracker:

    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    # Add an expense
    def add_expense(self, expense):
        self.expenses.append(expense)

    # Calculate total spending
    def total_spent(self):
        return sum(expense.amount for expense in self.expenses)

    # Calculate category-wise totals
    def totals_by_category(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category
            totals[category] = (
                totals.get(category, 0) + expense.amount
            )

        return totals

    # Find biggest expense
    def biggest_expense(self):
        if not self.expenses:
            return None

        return max(
            self.expenses,
            key=lambda expense: expense.amount
        )

    # Calculate monthly totals
    def monthly_totals(self):
        monthly = {}

        for expense in self.expenses:
            month = expense.date[:7]

            monthly[month] = (
                monthly.get(month, 0) + expense.amount
            )

        return monthly

    # Search expenses by description
    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        return [
            expense for expense in self.expenses
            if keyword in expense.description.lower()
        ]
