
from db import add_expense, get_all, totals_by_category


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


class ExpenseTracker:

    def add_expense(self, expense):
        return add_expense(
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        )

    def get_all_expenses(self):
        return get_all()

    def total_spent(self):
        expenses = self.get_all_expenses()
        return sum(expense[4] for expense in expenses)

    def totals_by_category(self, month=None):
        return totals_by_category(month)

    def biggest_expense(self):
        expenses = self.get_all_expenses()

        if not expenses:
            return None

        biggest = max(expenses, key=lambda expense: expense[4])
        return Expense(biggest[1], biggest[2], biggest[3], biggest[4])

    def monthly_totals(self):
        monthly = {}

        for expense in self.get_all_expenses():
            month = expense[1][:7]
            monthly[month] = monthly.get(month, 0) + expense[4]

        return monthly

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        return [
            expense for expense in self.get_all_expenses()
            if keyword in expense[3].lower()
        ]
