import pandas as pd
from datetime import date

customers = pd.read_csv("customers.csv")
accounts = pd.read_csv("accounts.csv")
loans = pd.read_csv("loans.csv")
transactions = pd.read_csv("transactions.csv")

today = pd.Timestamp.today().normalize()

def fix_future_dates(df, date_column, start_date):
    df[date_column] = pd.to_datetime(df[date_column])
    future_mask = df[date_column] > today

    df.loc[future_mask, date_column] = pd.to_datetime(
        pd.Series(
            pd.date_range(start=start_date, end=today, periods=future_mask.sum())
        ).sample(frac=1).values
    )

    df[date_column] = df[date_column].dt.date
    return df

customers = fix_future_dates(customers, "JoinDate", "2020-01-01")
accounts = fix_future_dates(accounts, "OpenDate", "2020-01-01")
transactions = fix_future_dates(transactions, "TransactionDate", "2021-01-01")

customers.to_csv("customers.csv", index=False)
accounts.to_csv("accounts.csv", index=False)
loans.to_csv("loans.csv", index=False)
transactions.to_csv("transactions.csv", index=False)

print("Future dates fixed successfully.")
print("Max JoinDate:", customers["JoinDate"].max())
print("Max OpenDate:", accounts["OpenDate"].max())
print("Max TransactionDate:", transactions["TransactionDate"].max())