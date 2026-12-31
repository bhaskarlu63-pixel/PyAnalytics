
from flask import Flask, render_template, request, redirect, url_for, flash
import db

app = Flask(__name__)
app.secret_key = "pyanalytics-secret-key"


# Dashboard page
@app.route("/")
def dashboard():
    expenses = db.get_all()

    total_spent = sum(float(expense[4]) for expense in expenses)

    # Convert category totals into a dictionary
    totals = dict(db.totals_by_category())

    return render_template(
        "index.html",
        total_spent=total_spent,
        totals=totals
    )


# View expenses and add new expense
@app.route("/expenses", methods=["GET", "POST"])
def expenses():

    # Add expense
    if request.method == "POST":

        date = request.form.get("date", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()
        amount_text = request.form.get("amount", "").strip()

        if not date or not category or not description:
            flash("Please fill in all fields.", "error")
            return redirect(url_for("expenses"))

        try:
            amount = float(amount_text)

            if amount <= 0:
                raise ValueError

        except (ValueError, TypeError):
            flash("Please enter a valid amount greater than zero.", "error")
            return redirect(url_for("expenses"))

        try:
            added = db.add_expense(
                date,
                category,
                description,
                amount
            )

            if added:
                flash("Expense added successfully!", "success")
            else:
                flash("This expense already exists.", "error")

        except Exception:
            flash("Could not save the expense. Please try again.", "error")

        return redirect(url_for("expenses"))

    # Month filter
    month = request.args.get("month", "").strip()

    all_expenses = db.get_all()

    if month:
        all_expenses = [
            expense for expense in all_expenses
            if expense[1].startswith(month)
        ]

    return render_template(
        "expenses.html",
        expenses=all_expenses,
        month=month
    )


# Delete expense
@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):

    try:
        deleted = db.delete_expense(expense_id)

        if deleted:
            flash("Expense deleted successfully!", "success")
        else:
            flash("Expense not found.", "error")

    except Exception:
        flash("Could not delete the expense.", "error")

    return redirect(url_for("expenses"))


if __name__ == "__main__":
    app.run(debug=True)
