import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Student Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Smart Student Expense Tracker")
st.write("Manage your money. Track your expenses. Save more!")

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(
        columns=["Type", "Category", "Amount"]
    )

st.sidebar.header("Add Transaction")

transaction_type = st.sidebar.selectbox(
    "Transaction Type",
    ["Expense", "Income"]
)

category = st.sidebar.selectbox(
    "Category",
    ["Food", "Travel", "Shopping",
     "Education", "Entertainment", "Other"]
)

amount = st.sidebar.number_input(
    "Amount (₹)", min_value=0
)

if st.sidebar.button("Add Transaction"):
    if amount > 0:
        new_data = pd.DataFrame([{
            "Type": transaction_type,
            "Category": category,
            "Amount": amount
        }])

        st.session_state.data = pd.concat(
            [st.session_state.data, new_data],
            ignore_index=True
        )
        st.sidebar.success("Transaction added!")

data = st.session_state.data

income = data[data["Type"] == "Income"]["Amount"].sum()
expenses = data[data["Type"] == "Expense"]["Amount"].sum()
balance = income - expenses

st.subheader("Monthly Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Income", f"₹{income:,.0f}")
c2.metric("Expenses", f"₹{expenses:,.0f}")
c3.metric("Balance", f"₹{balance:,.0f}")

st.subheader("Monthly Budget")

budget = st.number_input(
    "Set your budget (₹)",
    min_value=0,
    value=5000
)

remaining = budget - expenses

st.metric("Budget Remaining", f"₹{remaining:,.0f}")

if budget > 0:
    st.progress(min(expenses / budget, 1.0))

if expenses > budget:
    st.error("⚠️ You have exceeded your budget!")

st.subheader("Expense Analysis")

expense_data = data[data["Type"] == "Expense"]

if not expense_data.empty:
    chart = px.pie(
        expense_data,
        names="Category",
        values="Amount",
        title="Category-wise Expenses"
    )

    st.plotly_chart(chart, use_container_width=True)

st.subheader("Transaction History")
st.dataframe(data, use_container_width=True)

st.success("Your expense tracker is ready!")
