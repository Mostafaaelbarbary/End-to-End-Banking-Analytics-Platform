import pandas as pd
import random

customers = pd.read_csv("customers.csv")

branch_ids = list(range(1, 11))

customers["BranchID"] = [
    random.choice(branch_ids)
    for _ in range(len(customers))
]

customers.to_csv(
    "customers.csv",
    index=False
)

print(customers.head())

print(
    "\nBranch assignment completed successfully!"
)