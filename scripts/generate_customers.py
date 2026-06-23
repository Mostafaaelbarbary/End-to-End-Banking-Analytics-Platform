from faker import Faker
import pandas as pd
import random

fake = Faker()

customers = []

cities = [
    "Cairo",
    "Giza",
    "Alexandria",
    "Mansoura",
    "Tanta",
    "Assiut",
    "Ismailia",
    "Hurghada"
]

for customer_id in range(1, 10001):

    customers.append({
        "CustomerID": customer_id,
        "FirstName": fake.first_name(),
        "LastName": fake.last_name(),
        "Gender": random.choice(["Male", "Female"]),
        "Age": random.randint(18, 70),
        "City": random.choice(cities),
        "Income": random.randint(5000, 120000),
        "JoinDate": fake.date_between(
            start_date="-5y",
            end_date="today"
        )
    })

df = pd.DataFrame(customers)

df.to_csv(
    "customers.csv",
    index=False
)

print(df.head())
print("\nCustomers Generated Successfully!")