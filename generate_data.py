import pandas as pd
import numpy as np
import pyodbc
import matplotlib.pyplot as plt


np.random.seed(42)

n = 10000

first_names = [
    "Amit", "Rahul", "Priya", "Sneha", "Rohit",
    "Anjali", "Vikas", "Neha", "Arjun", "Pooja"
]

last_names = [
    "Sharma", "Verma", "Gupta", "Agarwal",
    "Singh", "Jain", "Patel", "Mehta"
]

cities = [
    "Delhi",
    "Mumbai",
    "Jaipur",
    "Pune",
    "Bangalore",
    "Hyderabad"
]

customers = pd.DataFrame({
    "customer_id": range(1, n + 1),

    "customer_name":
        np.random.choice(first_names, n) + " " +
        np.random.choice(last_names, n),

    "gender":
        np.random.choice(
            ["Male", "Female"],
            n
        ),

    "age":
        np.random.randint(
            18,
            70,
            n
        ),

    "city":
        np.random.choice(
            cities,
            n
        ),

    "join_date":
        pd.to_datetime(
            np.random.choice(
                pd.date_range(
                    "2020-01-01",
                    "2025-12-31"
                ),
                n
            )
        )
})

customers.to_csv(
    "customers.csv",
    index=False
)

print(customers.head())
print(f"\nTotal Records: {len(customers)}")






accounts = pd.DataFrame({
    "account_id": range(1, n + 1),
    "customer_id": np.random.randint(1, n + 1, n),
    "account_type": np.random.choice(["Savings", "Current"], n),
    "balance": np.random.randint(1000, 500000, n),
    "opening_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2020-01-01", "2025-12-31"),
            n
        )
    )
})
accounts.to_csv(
    "accounts.csv",
    index=False
)


loans = pd.DataFrame({
    "loan_id": range(1, n + 1),
    "customer_id": np.random.randint(1, n + 1, n),
    "loan_amount": np.random.randint(50000, 2000000, n),
    "interest_rate": np.round(
        np.random.uniform(7, 15, n),
        2
    ),
    "tenure_months": np.random.choice(
        [12, 24, 36, 48, 60],
        n
    ),
    "loan_status": np.random.choice(
        ["Active", "Closed", "Defaulted"],
        n
    )
})
loans.to_csv(
    "loans.csv",
    index=False
)
import pandas as pd
import numpy as np

n = 10000

transactions = pd.DataFrame({
    "transaction_id": range(1, n + 1),

    "account_id":
        np.random.randint(
            1,
            n + 1,
            n
        ),

    "transaction_type":
        np.random.choice(
            ["Credit", "Debit"],
            n
        ),

    "amount":
        np.random.randint(
            100,
            100000,
            n
        ),

    "transaction_date":
        np.random.choice(
            pd.date_range(
                "2024-01-01",
                "2025-12-31"
            ),
            n
        )
})







transactions.to_csv(
    "transactions.csv",
    index=False
)
# SQL Server Connection
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=bank_analytics;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

# -------------------------
# CUSTOMERS
# -------------------------
p1=r"C:\Users\user\Documents\project-2i\customers.csv"
customers = pd.read_csv(p1)

for _, row in customers.iterrows():
    cursor.execute("""
        INSERT INTO customers
        (customer_id, customer_name, gender, city, age, join_date)
        VALUES (?, ?, ?, ?, ?, ?)
    """,
    row["customer_id"],
    row["customer_name"],
    row["gender"],
    row["city"],
    row["age"],
    row["join_date"]
    )

conn.commit()
print("Customers inserted")

# -------------------------
# LOANS
# -------------------------
p2 = r"C:\Users\user\Documents\project-2i\loans.csv"
loans = pd.read_csv(p2)
for _, row in loans.iterrows():
    cursor.execute("""
        INSERT INTO loans
        (loan_id, customer_id, loan_amount,
         interest_rate, tenure_months, loan_status)
        VALUES (?, ?, ?, ?, ?, ?)
    """,
    row["loan_id"],
    row["customer_id"],
    row["loan_amount"],
    row["interest_rate"],
    row["tenure_months"],
    row["loan_status"]
    )

conn.commit()
print("Loans inserted")

# -------------------------
# ACCOUNTS
# -------------------------
p3=r"C:\Users\user\Documents\project-2i\accounts.csv"
accounts = pd.read_csv(p3)

for _, row in accounts.iterrows():
    cursor.execute("""
        INSERT INTO accounts
        (account_id, customer_id,
         account_type, balance, opening_date)
        VALUES (?, ?, ?, ?, ?)
    """,
    row["account_id"],
    row["customer_id"],
    row["account_type"],
    row["balance"],
    row["opening_date"]
    )

conn.commit()
print("Accounts inserted")

# -------------------------
# TRANSACTIONS
# -------------------------
p4=r"C:\Users\user\Documents\project-2i\transactions.csv"
transactions = pd.read_csv(p4)

for _, row in transactions.iterrows():

    cursor.execute("""
        INSERT INTO transactions
        (
            transaction_id,
            account_id,
            transaction_type,
            amount,
            transaction_date
        )
        VALUES (?, ?, ?, ?, ?)
    """,

    row["transaction_id"],
    row["account_id"],
    row["transaction_type"],
    row["amount"],
    row["transaction_date"]

    )
conn.commit()
print("Transactions inserted")

cursor.close()
conn.close()

print("All CSV files inserted successfully!")


