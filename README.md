# PyAnalytics – Local Automation & Data Processing Hub

**Developed by: Bhaskar LU**

## About the Project

PyAnalytics is a Python-based personal expense tracking system developed as part of my SkillMe Remote Python Internship.

The project helps users manage daily expenses, track spending, view category-wise reports, and analyze monthly expenses. It includes a command-line interface and a Flask-based web dashboard connected to an SQLite database.

## Features

- Add new expense records.
- View all saved expenses.
- Calculate total spending.
- View category-wise expense summaries.
- Filter expenses by month.
- Import expense records from CSV files.
- Store expense data in an SQLite database.
- Delete unwanted expense records.
- Validate expense amounts before saving.
- Display an interactive web dashboard.
- Run automated tests using pytest.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- CSV
- pytest
- Git and GitHub
- PyCharm

## Project Structure

```text
PyAnalytics/
│
├── data/
│   ├── expenses.csv
│   └── expenses_backup.csv
│
├── templates/
│   ├── index.html
│   └── expenses.html
│
├── app.py
├── db.py
├── main.py
├── tracker.py
├── storage.py
├── test_app.py
├── requirements.txt
├── expenses.db
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bhaskarlu63-pixel/PyAnalytics.git
```

### 2. Open the project folder

```bash
cd PyAnalytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask web application using:

```bash
flask --app app run
```

Open the following URL in your browser:

http://127.0.0.1:5000

## Running Automated Tests

Run the following command:

```bash
python -m pytest -v
```

The project includes four automated tests:

1. Testing expense addition.
2. Testing category-wise totals.
3. Testing invalid CSV row handling.
4. Testing monthly expense filtering.

## Database

The application uses SQLite to store expense records.

The database includes:
- Expense ID
- Date
- Category
- Description
- Amount

## Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and modular development.
- Object-oriented programming.
- Database management using SQLite.
- Building web applications using Flask.
- Handling CSV files and data validation.
- Writing automated tests using pytest.
- Managing projects using Git and GitHub.

## Future Improvements

- Add user authentication.
- Add graphical expense reports.
- Export monthly reports as CSV or PDF.
- Add monthly budget tracking.
- Improve the dashboard design.

## Author

**Bhaskar LU**

Python Developer Intern | Computer Science and Engineering Student

GitHub: https://github.com/bhaskarlu63-pixel

Project Repository: https://github.com/bhaskarlu63-pixel/PyAnalytics

---

**Developed as part of the SkillMe Remote Python Internship.**

*Learning, Building and Improving with Python.*