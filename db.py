
import sqlite3
import csv
from pathlib import Path

DB_FILE = Path(__file__).parent / "expenses.db"


# Connect to database and create table
def get_connection():
    conn = sqlite3.connect(DB_FILE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            UNIQUE(date, category, description, amount)
        )
    """)

    conn.commit()
    return conn


# Add expense
def add_expense(date, category, description, amount):
    conn = get_connection()

    try:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO expenses
            (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (
            date.strip(),
            category.strip().title(),
            description.strip(),
            amount
        ))

        conn.commit()
        return cursor.rowcount == 1

    finally:
        conn.close()


# Get all expenses
def get_all():
    conn = get_connection()

    try:
        cursor = conn.execute("""
            SELECT id, date, category, description, amount
            FROM expenses
            ORDER BY date, id
        """)

        return cursor.fetchall()

    finally:
        conn.close()


# Get category-wise totals
def totals_by_category(month=None):
    conn = get_connection()

    try:
        if month:
            cursor = conn.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY category
            """, (month + "%",))

        else:
            cursor = conn.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
                ORDER BY category
            """)

        return cursor.fetchall()

    finally:
        conn.close()


# Import CSV data
def import_csv(path):
    imported = 0
    skipped = 0

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_fields = {
                "date", "category", "description", "amount"
            }

            if not reader.fieldnames or not required_fields.issubset(
                set(reader.fieldnames)
            ):
                raise ValueError("CSV has missing or incorrect headers.")

            for row in reader:
                try:
                    date = (row.get("date") or "").strip()
                    category = (row.get("category") or "").strip()
                    description = (row.get("description") or "").strip()
                    amount_text = (row.get("amount") or "").strip()

                    if not date or not category or not description:
                        skipped += 1
                        continue

                    amount = float(amount_text)

                    if amount <= 0:
                        skipped += 1
                        continue

                    if add_expense(date, category, description, amount):
                        imported += 1
                    else:
                        skipped += 1

                except (ValueError, TypeError):
                    skipped += 1

    except FileNotFoundError:
        raise FileNotFoundError(f"CSV file not found: {path}")

    except OSError as error:
        raise OSError(f"Could not read CSV file: {error}")

    return imported, skipped


# Delete expense using its ID
def delete_expense(expense_id):
    conn = get_connection()

    try:
        cursor = conn.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        conn.commit()
        return cursor.rowcount > 0

    finally:
        conn.close()
