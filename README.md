# 💰 SpendWise – Student Expense Tracker

SpendWise is an interactive expense management web application
designed to help students track their daily expenses, manage
monthly budgets and analyze their spending habits.

The application provides a user-friendly dashboard, interactive
visualizations and expense reports.

## 🌐 Live Demo

[Launch SpendWise](https://spendwisegit-i8wmg6zn47tvbt299vxjw5.streamlit.app/)


## Features

- Add, edit and delete expenses
- Monthly budget management
- Automatic remaining balance calculation
- Budget alerts and progress tracking
- Month and year-based expense filtering
- Transaction search and category filters
- Interactive pie charts and bar graphs
- Downloadable CSV expense reports
- Permanent local storage using SQLite
- Session-based public demo mode
- Start Fresh option for personalized expense tracking
- Reload fictional sample data for demonstration

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- SQLite

## Project Structure

```text
Student_Expense_Tracker/
├── .streamlit/
│   └── config.toml
├── app.py
├── database.py
├── demo_database.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Harthika08/SpendWise.git
```

### 2. Navigate to the project directory

```bash
cd SpendWise
```

### 3. Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Application Modes

### Public Demo Mode

The default application mode uses Streamlit session state.
It allows visitors to explore the application using fictional
sample expenses without accessing other visitors' data.

Data may be lost when the session ends.

### Private Local Mode

To enable permanent SQLite storage on Windows PowerShell:

```powershell
$env:SPENDWISE_LOCAL = "1"
python -m streamlit run app.py
```

Local mode is intended for private single-user use and should
not be enabled on the public deployment.

## Future Enhancements

- User authentication
- Cloud database integration
- Recurring expense tracking
- AI-based spending predictions
- Personalized budget recommendations

## Learning Outcomes

Through this project, I gained practical experience in:

- Python application development
- Database management using SQLite
- CRUD operations
- Data analysis using Pandas
- Interactive data visualization using Plotly
- Web application development using Streamlit
- Modular programming and session management

## Author

Etukuri Harthika

B.Tech in Artificial Intelligence

Amrita Vishwa Vidyapeetham, Chennai Campus

## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Add Expense
![Add Expense](screenshots/add-expense.png)

### Transaction History
![Transactions](screenshots/transactions.png)

### Expense Analytics
![Analytics](screenshots/analytics.png)

### Manage Expenses
![Manage Expenses](screenshots/manage-expenses.png)
