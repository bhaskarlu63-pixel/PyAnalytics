# 🚀 PyAnalytics – Local Automation & Data Processing Hub

**A Python-based expense tracking and data processing application with a Flask web dashboard, SQLite database, and automated testing.**

🌐 **Live Demo:** https://pyanalytics-dashboard.onrender.com

💻 **GitHub Repository:** https://github.com/bhaskarlu63-pixel/PyAnalytics

---

## 🌟 Project Overview

PyAnalytics – Local Automation & Data Processing Hub is a Python application developed to simplify expense tracking, CSV data processing, and financial data analysis.

The project started as a command-line expense analyzer and was progressively enhanced with object-oriented programming, modular code organization, SQLite database integration, error handling, command-line arguments, and a Flask-based web dashboard.

The application allows users to manage expenses, view spending summaries, filter records by month, and analyze expenses by category.

## ✨ Key Features

### 1. Expense Management
- Add new expenses.
- View all recorded expenses.
- Delete existing expense records.
- Store expense information, including date, category, description, and amount.

### 2. Expense Analysis
- Calculate total spending.
- Display category-wise expense summaries.
- Identify the largest expense.
- Analyze monthly spending.
- View financial information in an organized format.

### 3. CSV Data Processing
- Import expense records from CSV files.
- Read and process structured expense data.
- Handle invalid or incomplete CSV records.
- Clean expense data before processing.

### 4. SQLite Database Integration
- Store expense records in an SQLite database.
- Perform database operations using SQL.
- Avoid duplicate expense entries.
- Retrieve and organize expense information.

### 5. Flask Web Dashboard
- Interactive web-based dashboard.
- Display total spending and category-wise summaries.
- Add and delete expenses through the web interface.
- Filter expenses by month.
- Use HTML templates for the user interface.

### 6. Automated Testing
- Automated testing using pytest.
- Test expense addition.
- Test category-wise totals.
- Test CSV import and invalid row handling.
- Test monthly expense filtering.

### 7. Command-Line Interface
- Command-line operations using argparse.
- Import expense data.
- Generate expense summaries.
- Add expense records through CLI commands.

### 8. JSON Reporting
- Export processed expense information into JSON format.
- Generate structured reports for further analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework |
| SQLite | Database management |
| HTML | Web page structure |
| CSS | Web interface styling |
| CSV | Data processing |
| JSON | Report generation |
| Argparse | Command-line interface |
| Pytest | Automated testing |
| Git & GitHub | Version control |
| Render | Web application deployment |

## 📂 Project Structure

```text
PyAnalytics/
│
├── data/
│   └── expenses.csv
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
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

Follow these steps to run PyAnalytics on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/bhaskarlu63-pixel/PyAnalytics.git
```

### Step 2: Navigate to the Project Directory

```bash
cd PyAnalytics
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Flask Application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## 🧪 Running Automated Tests

This project uses pytest to verify application functionality.

Run the following command:

```bash
pytest -v
```

The automated tests cover:

- Adding expenses.
- Calculating category-wise totals.
- Importing CSV files while skipping invalid rows.
- Filtering expenses by month.

## 🌐 Live Application

Try the deployed application:

**https://pyanalytics-dashboard.onrender.com**

The application is deployed using Render as a Python Flask web service.

**Note:** The current deployment uses a local SQLite database. Data stored on Render's free service may not persist after restarts or redeployments.

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and object-oriented concepts.
- Building modular and maintainable applications.
- Reading, processing, and validating CSV data.
- Working with SQLite databases.
- Developing web applications using Flask.
- Implementing CRUD operations.
- Handling application errors and invalid inputs.
- Writing automated tests using pytest.
- Using Git and GitHub for version control.
- Deploying a Python application using Render.

## 🔮 Future Improvements

- Integrate a persistent cloud database.
- Add user authentication and account management.
- Introduce interactive charts and data visualizations.
- Generate downloadable PDF and Excel reports.
- Add advanced expense analytics.
- Improve the dashboard's responsive design.
- Add date-range and category-based filtering.

## 👨‍💻 Author

**Bhaskar LU**

Python Developer | Engineering Student | Technology Enthusiast

- **GitHub Profile:** https://github.com/bhaskarlu63-pixel
- **Project Repository:** https://github.com/bhaskarlu63-pixel/PyAnalytics
- **Live Demo:** https://pyanalytics-dashboard.onrender.com

---

⭐ If you find this project useful, consider giving the repository a star!

**Built with Python, curiosity, and continuous learning.**