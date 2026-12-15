import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

# ---------------- STORAGE MODE ----------------

LOCAL_MODE = os.getenv("SPENDWISE_LOCAL") == "1"

if LOCAL_MODE:

    from database import (
        create_table,
        add_expense,
        get_expenses,
        update_expense,
        delete_expense,
        create_budget_table,
        save_budget,
        get_budget
    )

else:

    from demo_database import (
        create_table,
        add_expense,
        get_expenses,
        update_expense,
        delete_expense,
        create_budget_table,
        save_budget,
        get_budget,
        start_fresh,
        load_sample_data
    )

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="SpendWise",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize storage
create_table()
create_budget_table()

st.title("💰 SpendWise")
st.caption("Your personal student expense and budget manager")

# ---------------- SIDEBAR ----------------

st.sidebar.header("Budget Settings")

# Display storage mode
if LOCAL_MODE:

    st.sidebar.success("Local Mode - SQLite Storage")

else:

    st.sidebar.info("Demo Mode - Temporary Storage")

    st.sidebar.caption(
        "Sample data is fictional. Changes may be lost "
        "when the session ends."
    )

    # Demo control buttons
    st.sidebar.subheader("Demo Controls")

    st.sidebar.button(
        "Start Fresh",
        on_click=start_fresh,
        use_container_width=True
    )

    st.sidebar.button(
        "Load Sample Data",
        on_click=load_sample_data,
        use_container_width=True
    )

    st.sidebar.caption(
        "These buttons replace all expenses and budgets "
        "in your current demo session."
    )

    st.sidebar.divider()

# Month selection
month = st.sidebar.selectbox(
    "Select Month",
    list(range(1, 13)),
    index=datetime.now().month - 1
)

# Year selection
year = st.sidebar.number_input(
    "Select Year",
    min_value=2000,
    max_value=2100,
    value=datetime.now().year
)

# Retrieve saved monthly budget
budget = get_budget(month, year)

new_budget = st.sidebar.number_input(
    "Set Monthly Budget (₹)",
    min_value=0.0,
    step=100.0,
    value=float(budget),
    key=f"budget_{month}_{year}"
)

# Save monthly budget
if st.sidebar.button("Save Budget"):

    save_budget(month, year, new_budget)

    st.rerun()

st.sidebar.caption(f"Saved Budget: ₹{budget:,.2f}")

# Expense categories
categories = [
    "Food",
    "Travel",
    "Education",
    "Shopping",
    "Entertainment",
    "Health",
    "Other"
]

# ---------------- NAVIGATION TABS ----------------

dashboard, add_tab, history_tab, analytics_tab, manage_tab = st.tabs([
    "📊 Dashboard",
    "➕ Add Expense",
    "📋 Transactions",
    "📈 Analytics",
    "⚙️ Manage Expenses"
])

# ---------------- ADD EXPENSE TAB ----------------

with add_tab:

    st.subheader("Add New Expense")

    date = st.date_input("Select Date")

    description = st.text_input(
        "Enter Expense Description"
    )

    category = st.selectbox(
        "Select Category",
        categories
    )

    amount = st.number_input(
        "Enter Amount (₹)",
        min_value=0.0,
        step=1.0
    )

    if st.button("Add Expense", type="primary"):

        if description.strip() == "" or amount <= 0:

            st.error("Please enter valid expense details.")

        else:

            add_expense(
                date,
                description,
                category,
                amount
            )

            st.success("Expense added successfully!")

# ---------------- RETRIEVE EXPENSES ----------------

records = get_expenses()

monthly_expenses = []

# Filter records by month and year
for record in records:

    expense_date = datetime.strptime(
        record[1],
        "%Y-%m-%d"
    )

    if expense_date.month == month and expense_date.year == year:

        expense = {
            "ID": record[0],
            "Date": expense_date.date(),
            "Description": record[2],
            "Category": record[3],
            "Amount": record[4]
        }

        monthly_expenses.append(expense)

# Calculate total expenses
total = 0

for expense in monthly_expenses:

    total += expense["Amount"]

# Calculate remaining balance
remaining = budget - total

# ---------------- DASHBOARD TAB ----------------

with dashboard:

    st.subheader("Budget Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Monthly Budget",
        f"₹{budget:,.2f}"
    )

    col2.metric(
        "Total Expenses",
        f"₹{total:,.2f}"
    )

    if budget > 0:

        col3.metric(
            "Remaining Balance",
            f"₹{remaining:,.2f}"
        )

    else:

        col3.metric(
            "Remaining Balance",
            "Not set"
        )

    col4.metric(
        "Total Transactions",
        len(monthly_expenses)
    )

    st.divider()

    # Budget alerts
    st.subheader("Budget Status")

    if budget == 0:

        st.info("Please set your monthly budget.")

    elif total > budget:

        st.error("Warning! You have exceeded your budget.")

    elif total == budget:

        st.warning("You have used your entire budget.")

    elif total >= 0.8 * budget:

        st.warning("You have used 80% or more of your budget.")

    else:

        st.success("You are within your budget.")

    # Budget progress bar
    if budget > 0:

        progress = min(total / budget, 1.0)

        st.progress(progress)

        st.write(
            f"Budget used: {(total / budget) * 100:.2f}%"
        )

    st.divider()

    # Recent transactions
    st.subheader("Recent Transactions")

    if monthly_expenses:

        recent = pd.DataFrame(monthly_expenses)

        recent = recent.sort_values(
            by="ID",
            ascending=False
        ).head(5)

        st.dataframe(
            recent,
            hide_index=True
        )

    else:

        st.info("No transactions available.")

# ---------------- TRANSACTIONS TAB ----------------

with history_tab:

    st.subheader("Monthly Expense History")

    if monthly_expenses:

        report = pd.DataFrame(monthly_expenses)

        # Search and filter inputs
        col1, col2 = st.columns(2)

        with col1:

            search = st.text_input(
                "Search Expense",
                placeholder="Enter expense description"
            )

        with col2:

            selected_category = st.selectbox(
                "Filter by Category",
                ["All"] + categories
            )

        # Copy original DataFrame
        filtered_report = report.copy()

        # Search by description
        if search:

            filtered_report = filtered_report[
                filtered_report["Description"].str.contains(
                    search,
                    case=False,
                    regex=False,
                    na=False
                )
            ]

        # Filter by category
        if selected_category != "All":

            filtered_report = filtered_report[
                filtered_report["Category"] == selected_category
            ]

        # Display filtered expense history
        if not filtered_report.empty:

            st.dataframe(
                filtered_report,
                hide_index=True
            )

            # Filtered expense summary
            col3, col4 = st.columns(2)

            col3.metric(
                "Matching Transactions",
                len(filtered_report)
            )

            col4.metric(
                "Filtered Expenses",
                f"₹{filtered_report['Amount'].sum():,.2f}"
            )

            # Convert filtered report into CSV
            csv_data = filtered_report.to_csv(
                index=False
            ).encode("utf-8-sig")

            # Download report
            st.download_button(
                label="Download Expense Report",
                data=csv_data,
                file_name=f"Expenses_{month}_{year}.csv",
                mime="text/csv"
            )

        else:

            st.warning("No matching expenses found.")

    else:

        st.info("No expenses added for this month.")

# ---------------- ANALYTICS TAB ----------------

with analytics_tab:

    st.subheader("Expense Analytics")

    if monthly_expenses:

        df = pd.DataFrame(monthly_expenses)

        # Calculate category-wise expenses
        category_total = df.groupby(
            "Category"
        )["Amount"].sum().reset_index()

        chart1, chart2 = st.columns(2)

        # Doughnut chart
        with chart1:

            pie_chart = px.pie(
                category_total,
                names="Category",
                values="Amount",
                title="Category-wise Spending",
                hole=0.4
            )

            st.plotly_chart(pie_chart)

        # Bar chart
        with chart2:

            bar_chart = px.bar(
                category_total,
                x="Category",
                y="Amount",
                color="Category",
                title="Expense Comparison by Category"
            )

            st.plotly_chart(bar_chart)

    else:

        st.info("Add expenses to view spending analytics.")

# ---------------- MANAGE EXPENSES TAB ----------------

with manage_tab:

    st.subheader("Manage Expenses")

    if monthly_expenses:

        expense_ids = []

        # Retrieve expense IDs
        for expense in monthly_expenses:

            expense_ids.append(expense["ID"])

        selected_id = st.selectbox(
            "Select Expense ID",
            expense_ids
        )

        # Find selected expense
        selected_expense = None

        for expense in monthly_expenses:

            if expense["ID"] == selected_id:

                selected_expense = expense
                break

        # Select operation
        operation = st.radio(
            "Select Operation",
            ["Edit Expense", "Delete Expense"]
        )

        # ---------------- EDIT EXPENSE ----------------

        if operation == "Edit Expense":

            new_date = st.date_input(
                "Update Date",
                value=selected_expense["Date"],
                key=f"date_{selected_id}"
            )

            new_description = st.text_input(
                "Update Description",
                value=selected_expense["Description"],
                key=f"description_{selected_id}"
            )

            new_category = st.selectbox(
                "Update Category",
                categories,
                index=categories.index(
                    selected_expense["Category"]
                ),
                key=f"category_{selected_id}"
            )

            new_amount = st.number_input(
                "Update Amount (₹)",
                min_value=0.0,
                value=float(selected_expense["Amount"]),
                key=f"amount_{selected_id}"
            )

            if st.button("Update Expense"):

                if new_description.strip() == "" or new_amount <= 0:

                    st.error("Please enter valid expense details.")

                else:

                    update_expense(
                        selected_id,
                        new_date,
                        new_description,
                        new_category,
                        new_amount
                    )

                    st.rerun()

        # ---------------- DELETE EXPENSE ----------------

        elif operation == "Delete Expense":

            st.write(
                "Selected Expense:",
                selected_expense["Description"]
            )

            st.warning(
                "Are you sure you want to delete this expense?"
            )

            confirm = st.checkbox(
                "Confirm deletion",
                key=f"delete_{selected_id}"
            )

            if st.button("Delete Expense"):

                if confirm:

                    delete_expense(selected_id)

                    st.rerun()

                else:

                    st.error("Please confirm deletion.")

    else:

        st.info("No expenses available for editing or deletion.")
