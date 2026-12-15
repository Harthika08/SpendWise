import sqlite3


# Create expense table
def create_table():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Add a new expense
def add_expense(date, description, category, amount):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses (date, description, category, amount)
        VALUES (?, ?, ?, ?)
    """, (str(date), description, category, amount))

    conn.commit()
    conn.close()


# Retrieve all expenses
def get_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    conn.close()

    return records


# Update an existing expense
def update_expense(id, date, description, category, amount):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET date = ?, description = ?, category = ?, amount = ?
        WHERE id = ?
    """, (str(date), description, category, amount, id))

    conn.commit()
    conn.close()


# Delete an expense
def delete_expense(id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM expenses WHERE id = ?
    """, (id,))

    conn.commit()
    conn.close()


# Create monthly budget table
def create_budget_table():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            month INTEGER NOT NULL,
            year INTEGER NOT NULL,
            amount REAL NOT NULL,
            PRIMARY KEY (month, year)
        )
    """)

    conn.commit()
    conn.close()


# Save or update monthly budget
def save_budget(month, year, amount):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO budgets (month, year, amount)
        VALUES (?, ?, ?)
        ON CONFLICT(month, year)
        DO UPDATE SET amount = excluded.amount
    """, (month, year, amount))

    conn.commit()
    conn.close()


# Retrieve monthly budget
def get_budget(month, year):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT amount FROM budgets
        WHERE month = ? AND year = ?
    """, (month, year))

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]
    else:
        return 0.0