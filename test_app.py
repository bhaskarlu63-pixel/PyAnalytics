
import pytest
import db
import app as flask_app


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    """Create a separate temporary database for testing."""
    test_db = tmp_path / "test_expenses.db"
    monkeypatch.setattr(db, "DB_FILE", test_db)

    # Initialize the database
    conn = db.get_connection()
    conn.close()

    return test_db


def test_add_expense(test_database):
    """Test adding a valid expense."""
    result = db.add_expense(
        "2025-03-01", "Food", "Breakfast", 120
    )

    assert result is True
    assert len(db.get_all()) == 1


def test_category_totals(test_database):
    """Test category-wise expense totals."""
    db.add_expense("2025-03-01", "Food", "Breakfast", 120)
    db.add_expense("2025-03-02", "Food", "Lunch", 220)
    db.add_expense("2025-03-03", "Transport", "Bus", 45)

    totals = dict(db.totals_by_category())

    assert totals["Food"] == 340
    assert totals["Transport"] == 45


def test_import_csv_skips_bad_rows(test_database, tmp_path):
    """Test that invalid CSV rows are skipped."""
    csv_file = tmp_path / "test.csv"

    csv_file.write_text(
        "date,category,description,amount\n"
        "2025-03-01,Food,Breakfast,120\n"
        "2025-03-02,Food,Lunch,abc\n"
        "2025-03-03,Food,Snacks,-50\n"
        ",Food,Missing date,100\n",
        encoding="utf-8"
    )

    imported, skipped = db.import_csv(csv_file)

    assert imported == 1
    assert skipped == 3


def test_month_filter(test_database):
    """Test filtering expenses by month."""
    db.add_expense("2025-03-01", "Food", "Breakfast", 120)
    db.add_expense("2025-04-01", "Food", "Dinner", 200)

    flask_app.app.config["TESTING"] = True
    client = flask_app.app.test_client()

    response = client.get("/expenses?month=2025-03")

    assert response.status_code == 200
    assert b"Breakfast" in response.data
    assert b"Dinner" not in response.data
