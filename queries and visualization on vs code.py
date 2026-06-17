import pandas as pd
import pyodbc
import matplotlib.pyplot as plt


conn = pyodbc.connect(
    "DRIVER={SQL Server};"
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

print(customers.head())



#customer segment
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

print(
    cust_seg[
        ["customer_id",
         "balance",
         "segment"]
    ].head()
)
print(
    cust_seg["segment"]
    .value_counts()
)    


#FRAUD DETECTION
#large transaction fraud
fraud1 = transactions[
    transactions["amount"] > 90000
]

print("Large Transaction Fraud")
print(fraud1.head())
print("Count:", len(fraud1))

#high frequency fraud
fraud2 = transactions.groupby(
    ["account_id", "transaction_date"]
).size().reset_index(
    name="txn_count"
)

fraud2 = fraud2[
    fraud2["txn_count"] >= 5
]

print(
    "High Frequency Fraud Accounts"
)

print(fraud2)
#account drain fraud
fraud4 = accounts.merge(
    transactions,
    on="account_id"
)

fraud4 = fraud4[
    (fraud4["transaction_type"]=="Debit")
    &
    (
        fraud4["amount"]
        >
        fraud4["balance"]*0.90
    )
]

print(fraud4.head())

print(
    "\nTotal Account Drain Frauds:",
    len(fraud4)
)

#unusal amount fraud
avg_txn = transactions.groupby(
    "account_id"
)["amount"].mean().reset_index()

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

print(fraud5.head())

print(
    "\nTotal Unusual Amount Frauds:",
    len(fraud5)
)
#loan default fraud
fraud6 = loans[
    loans["loan_status"]=="Defaulted"
]

print(fraud6.head())

print(
    "\nTotal Loan Default Cases:",
    len(fraud6)
)
#loan risk analysis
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

print(
    loans[
        ["loan_amount",
         "risk_level"]
    ].head()
)
print(
    loans["risk_level"]
    .value_counts()
)
#additional queies
#total amount
print(
    "Total Customers:",
    len(customers)
)
#total accounts
print(
    "Total Accounts:",
   
    len(accounts)
)
#total transaction
print(
    "Total Transactions:",
    len(transactions)
)
#total loans
print(
    "Total Loans:",
    len(loans)
)
#total loan ammount
print(
    loans["loan_amount"]
    .sum()
)
#avg acc blance
print(
    accounts["balance"]
    .mean()
)
#Top 10 Customers by Balance
top_customers = cust_seg.sort_values(
    by="balance",
    ascending=False
)

print(
    top_customers[
        ["customer_name",
         "balance"]
    ].head(10)
)
#City Wise Customers
print(
    customers["city"]
    .value_counts()
)
#Loan Status Summary
print(
    loans["loan_status"]
    .value_counts()
)
# ==========================================
# Query 1: Customers by City
# ==========================================
query = """
SELECT city, COUNT(*) AS total_customers
FROM customers
GROUP BY city
"""

df = pd.read_sql(query, conn)

# ==========================================
# Bar Chart
# ==========================================
plt.figure(figsize=(8,5))
plt.bar(df["city"], df["total_customers"])

plt.title("Customers by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")

plt.show()






# ==========================================
# Loan Status Distribution
# ==========================================

query = """
SELECT loan_status,
       COUNT(*) AS total_loans
FROM loans
GROUP BY loan_status
"""

df = pd.read_sql(query, conn)

plt.figure(figsize=(6,6))

plt.pie(
    df["total_loans"],
    labels=df["loan_status"],
    autopct="%1.1f%%"
)

plt.title("Loan Status Distribution")

plt.show()
# ==========================================
# Monthly Transaction Trend
# ==========================================

query = """
SELECT
    YEAR(transaction_date) AS yr,
    MONTH(transaction_date) AS mn,
    SUM(amount) AS total_amount
FROM transactions
GROUP BY
    YEAR(transaction_date),
    MONTH(transaction_date)
ORDER BY yr,mn
"""

df = pd.read_sql(query, conn)

plt.figure(figsize=(12,5))

plt.plot(
    range(len(df)),
    df["total_amount"],
    marker='o'
)

plt.title("Monthly Transaction Trend")
plt.xlabel("Month")
plt.ylabel("Total Amount")

plt.grid()

plt.show()
# ==========================================
# Top 10 Accounts
# ==========================================

query = """
SELECT TOP 10
account_id,
balance
FROM accounts
ORDER BY balance DESC
"""

df = pd.read_sql(query, conn)

plt.figure(figsize=(10,5))

plt.bar(
    df["account_id"].astype(str),
    df["balance"]
)

plt.title("Top 10 Account Balances")
plt.xlabel("Account ID")
plt.ylabel("Balance")

plt.xticks(rotation=45)

plt.show()
# ==========================================
# Age Distribution
# ==========================================

query = """
SELECT age
FROM customers
"""

df = pd.read_sql(query, conn)

plt.figure(figsize=(8,5))

plt.hist(
    df["age"],
    bins=10
)

plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")

plt.show()

