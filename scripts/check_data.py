import pandas as pd

files = {
    "Customers": "customers.csv",
    "Accounts": "accounts.csv",
    "Loans": "loans.csv",
    "Transactions": "transactions.csv",
    "Branches": "branches.csv"
}

for name, file in files.items():
    df = pd.read_csv(file)
    print(f"{name}: {len(df):,} rows")
    print(df.head(2))
    print("-" * 50)