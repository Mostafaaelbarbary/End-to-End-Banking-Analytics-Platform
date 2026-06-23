import pandas as pd
import random
from faker import Faker

fake = Faker()

customers = pd.read_csv("customers.csv")

loan_types = [
    "Personal Loan",
    "Car Loan",
    "Mortgage",
    "Business Loan"
]

loan_statuses = [
    "Active",
    "Approved",
    "Closed",
    "Rejected"
]

loans = []

loan_id = 1

for customer_id in customers["CustomerID"]:

    # Only some customers have loans
    if random.random() < 0.35:

        loans.append({
            "LoanID": loan_id,
            "CustomerID": customer_id,
            "LoanType": random.choice(loan_types),
            "LoanAmount": round(
                random.uniform(10000, 2000000),
                2
            ),
            "InterestRate": round(
                random.uniform(5, 22),
                2
            ),
            "LoanTermMonths": random.choice(
                [12,24,36,48,60,84,120,180,240]
            ),
            "LoanStatus": random.choice(
                loan_statuses
            )
        })

        loan_id += 1

df_loans = pd.DataFrame(loans)

df_loans.to_csv(
    "loans.csv",
    index=False
)

print(df_loans.head())
print(f"\nLoans Generated Successfully: {len(df_loans)}")