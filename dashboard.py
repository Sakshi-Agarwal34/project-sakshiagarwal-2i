import streamlit as st
import pandas as pd
import pyodbc
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Bank Analytics Dashboard",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Bank Analytics & Fraud Detection Dashboard")

# =====================================================
# DATABASE CONNECTION
# =====================================================

@st.cache_data
def load_data():

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=bank_analytics;"
        "Trusted_Connection=yes;"
    )

    customers = pd.read_sql(
        "SELECT * FROM customers",
        conn
    )

    accounts = pd.read_sql(
        "SELECT * FROM accounts",
        conn
    )

    transactions = pd.read_sql(
        "SELECT * FROM transactions",
        conn
    )

    loans = pd.read_sql(
        "SELECT * FROM loans",
        conn
    )

    conn.close()

    return customers, accounts, transactions, loans


customers, accounts, transactions, loans = load_data()

# =====================================================
# KPI SECTION
# =====================================================

total_loan_amount = loans["loan_amount"].sum()
avg_balance = accounts["balance"].mean()

st.header("Dashboard Summary")

c1, c2, c3, c4, c5, c6 = st.columns(6)

c1.metric("Customers", len(customers))
c2.metric("Accounts", len(accounts))
c3.metric("Transactions", len(transactions))
c4.metric("Loans", len(loans))
c5.metric("Avg Balance", f"{avg_balance:,.0f}")
c6.metric("Loan Amount", f"{total_loan_amount:,.0f}")

# =====================================================
# TABS
# =====================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Customers",
    "Accounts",
    "Transactions",
    "Fraud Detection",
    "Loans"
])

# =====================================================
# CUSTOMER ANALYSIS
# =====================================================

with tab1:

    st.subheader("Customers By City")

    city_df = (
        customers["city"]
        .value_counts()
        .reset_index()
    )

    city_df.columns = ["City", "Customers"]

    fig = px.bar(
        city_df,
        x="City",
        y="Customers",
        color="Customers"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Age Distribution")

    fig = px.histogram(
        customers,
        x="age",
        nbins=10
    )

    st.plotly_chart(fig, use_container_width=True)

    cust_seg = customers.merge(
        accounts,
        on="customer_id"
    )

    def segment(balance):

        if balance > 300000:
            return "Premium"

        elif balance > 150000:
            return "Gold"

        elif balance > 50000:
            return "Silver"

        else:
            return "Basic"

    cust_seg["segment"] = cust_seg[
        "balance"
    ].apply(segment)

    st.subheader("Customer Segmentation")

    seg_df = (
        cust_seg["segment"]
        .value_counts()
        .reset_index()
    )

    seg_df.columns = [
        "Segment",
        "Count"
    ]

    fig = px.bar(
        seg_df,
        x="Segment",
        y="Count",
        color="Segment"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader(
        "Top 10 Customers By Balance"
    )

    top_customers = cust_seg.sort_values(
        by="balance",
        ascending=False
    )

    st.dataframe(
        top_customers[
            [
                "customer_name",
                "balance"
            ]
        ].head(10)
    )

# =====================================================
# ACCOUNT ANALYSIS
# =====================================================

with tab2:

    st.subheader(
        "Average Account Balance"
    )

    st.metric(
        "Average Balance",
        f"{accounts['balance'].mean():,.0f}"
    )

    st.subheader(
        "Top 10 Accounts"
    )

    top_accounts = accounts.sort_values(
        by="balance",
        ascending=False
    ).head(10)

    fig = px.bar(
        top_accounts,
        x="account_id",
        y="balance",
        color="balance"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# TRANSACTION ANALYSIS
# =====================================================

with tab3:

    st.subheader(
        "Monthly Transaction Trend"
    )

    transactions[
        "transaction_date"
    ] = pd.to_datetime(
        transactions[
            "transaction_date"
        ]
    )

    monthly = (
        transactions
        .groupby(
            transactions[
                "transaction_date"
            ].dt.to_period("M")
        )["amount"]
        .sum()
        .reset_index()
    )

    monthly[
        "transaction_date"
    ] = monthly[
        "transaction_date"
    ].astype(str)

    fig = px.line(
        monthly,
        x="transaction_date",
        y="amount",
        markers=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# FRAUD DETECTION
# =====================================================

with tab4:

    fraud1 = transactions[
        transactions["amount"] > 90000
    ]

    fraud2 = transactions.groupby(
        [
            "account_id",
            "transaction_date"
        ]
    ).size().reset_index(
        name="txn_count"
    )

    fraud2 = fraud2[
        fraud2["txn_count"] >= 5
    ]

    fraud4 = accounts.merge(
        transactions,
        on="account_id"
    )

    fraud4 = fraud4[
        (
            fraud4["transaction_type"]
            == "Debit"
        )
        &
        (
            fraud4["amount"]
            >
            fraud4["balance"] * 0.90
        )
    ]

    avg_txn = (
        transactions
        .groupby("account_id")
        ["amount"]
        .mean()
        .reset_index()
    )

    avg_txn.columns = [
        "account_id",
        "avg_amount"
    ]

    fraud5 = transactions.merge(
        avg_txn,
        on="account_id"
    )

    fraud5 = fraud5[
        fraud5["amount"]
        >
        fraud5["avg_amount"] * 10
    ]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Large Transactions",
        len(fraud1)
    )

    c2.metric(
        "High Frequency",
        len(fraud2)
    )

    c3.metric(
        "Account Drain",
        len(fraud4)
    )

    c4.metric(
        "Unusual Amount",
        len(fraud5)
    )

    st.subheader(
        "Large Transaction Fraud Records"
    )

    st.dataframe(
        fraud1.head(50)
    )

# =====================================================
# LOAN ANALYSIS
# =====================================================

with tab5:

    st.subheader(
        "Loan Status Distribution"
    )

    loan_status = (
        loans["loan_status"]
        .value_counts()
        .reset_index()
    )

    loan_status.columns = [
        "Status",
        "Count"
    ]

    fig = px.pie(
        loan_status,
        names="Status",
        values="Count"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    def risk(amount):

        if amount > 1500000:
            return "High Risk"

        elif amount > 500000:
            return "Medium Risk"

        else:
            return "Low Risk"

    loans["risk_level"] = loans[
        "loan_amount"
    ].apply(risk)

    st.subheader(
        "Loan Risk Analysis"
    )

    risk_df = (
        loans["risk_level"]
        .value_counts()
        .reset_index()
    )

    risk_df.columns = [
        "Risk Level",
        "Count"
    ]

    fig = px.bar(
        risk_df,
        x="Risk Level",
        y="Count",
        color="Risk Level"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    default_loans = loans[
        loans["loan_status"]
        ==
        "Defaulted"
    ]

    st.metric(
        "Default Cases",
        len(default_loans)
    )

    st.dataframe(
        default_loans.head(50)
    )