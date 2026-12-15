import streamlit as st
from datetime import date


# Initialize fictional sample expenses
def create_table():
    if "demo_expenses" not in st.session_state:

        today = str(date.today())

        st.session_state.demo_expenses = [
            (1, today, "College lunch", "Food", 150.0),
            (2, today, "Bus ticket", "Travel", 50.0),
            (3, today, "Notebook", "Education", 200.0)
        ]

        st.session_state.next_id = 4


# Add expense
def add_expense(date, description, category, amount):

    id = st.session_state.next_id

    st.session_state.demo_expenses.append(
        (id, str(date), description, category, amount)
    )

    st.session_state.next_id += 1


# Retrieve expenses
def get_expenses():
    return st.session_state.demo_expenses


# Update expense
def update_expense(id, date, description, category, amount):

    for i, expense in enumerate(st.session_state.demo_expenses):

        if expense[0] == id:

            st.session_state.demo_expenses[i] = (
                id, str(date), description, category, amount
            )

            break


# Delete expense
def delete_expense(id):

    st.session_state.demo_expenses = [
        expense for expense in st.session_state.demo_expenses
        if expense[0] != id
    ]


# Initialize monthly budgets
def create_budget_table():

    if "demo_budgets" not in st.session_state:

        today = date.today()

        st.session_state.demo_budgets = {
            (today.month, today.year): 5000.0
        }


# Save budget
def save_budget(month, year, amount):

    st.session_state.demo_budgets[(month, year)] = amount


# Retrieve budget
def get_budget(month, year):

    return st.session_state.demo_budgets.get((month, year), 0.0)
# Clear old widget values
def reset_widgets():

    prefixes = (
        "budget_",
        "date_",
        "description_",
        "category_",
        "amount_",
        "delete_"
    )

    for key in list(st.session_state.keys()):
        if key.startswith(prefixes):
            del st.session_state[key]


# Start with an empty expense tracker
def start_fresh():

    st.session_state.demo_expenses = []

    st.session_state.demo_budgets = {}

    st.session_state.next_id = 1

    reset_widgets()


# Restore fictional sample data
def load_sample_data():

    st.session_state.pop("demo_expenses", None)
    st.session_state.pop("demo_budgets", None)

    create_table()
    create_budget_table()

    reset_widgets()
