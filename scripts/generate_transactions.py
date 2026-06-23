import pandas as pd
import random
from faker import Faker

fake = Faker()

accounts = pd.read_csv("accounts.csv")

transactions = []

transaction_types = [
    "Deposit",
    "Withdrawal",
    "Transfer"
]

channels = [
    "ATM",
    "Mobile App",
    "Online Banking",
    "Branch"
]

transaction_id = 1

for account_id in accounts["AccountID"]:

    num_transactions = random.randint(10, 50)

    for _ in range(num_transactions):

        transactions.append({
            "TransactionID": transaction_id,
            "AccountID": account_id,
            "TransactionDate": fake.date_between(
                start_date="-3y",
                end_date="today"
            ),
            "TransactionType": random.choice(
                transaction_types
            ),
            "Amount": round(
                random.uniform(100, 50000),
                2
            ),
            "Channel": random.choice(
                channels
            )
        })

        transaction_id += 1

df_transactions = pd.DataFrame(
    transactions
)

df_transactions.to_csv(
    "transactions.csv",
    index=False
)

print(df_transactions.head())
print(
    f"\nTransactions Generated Successfully: {len(df_transactions)}"
)