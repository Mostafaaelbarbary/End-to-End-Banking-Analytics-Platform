import pandas as pd
import random
from faker import Faker

fake = Faker()

customers = pd.read_csv("customers.csv")

accounts = []
account_types = ["Savings", "Current", "Salary", "Business"]
statuses = ["Active", "Active", "Active", "Dormant", "Closed"]

account_id = 1

for customer_id in customers["CustomerID"]:
    num_accounts = random.choice([1, 1, 1, 2])

    for _ in range(num_accounts):
        accounts.append({
            "AccountID": account_id,
            "CustomerID": customer_id,
            "AccountType": random.choice(account_types),
            "Balance": round(random.uniform(1000, 500000), 2),
            "OpenDate": fake.date_between(start_date="-5y", end_date="today"),
            "Status": random.choice(statuses)
        })
        account_id += 1

df_accounts = pd.DataFrame(accounts)
df_accounts.to_csv("accounts.csv", index=False)

print(df_accounts.head())
print(df_accounts["OpenDate"].max())
print(f"\nAccounts Generated Successfully: {len(df_accounts)} accounts")