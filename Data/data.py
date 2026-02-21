import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker("en_IN")
np.random.seed(42)

NUM_USERS = 10000

users = []
fraud = []
transactions = []
loans = []

cities = ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Pune"]
education_levels = ["10th", "12th", "Graduate", "Post-Graduate"]
employment_types = ["Student", "Salaried", "Self-Employed"]

for uid in range(1, NUM_USERS + 1):
    age = random.randint(21, 60)
    employment = random.choice(employment_types)

    if employment == "Student":
        income = random.randint(10000, 25000)
        exp = 0
    elif employment == "Salaried":
        exp = random.randint(1, max(1, age - 21))
        income = exp * random.randint(8000, 15000)
    else:
        exp = random.randint(1, max(1, age - 21))
        income = exp * random.randint(10000, 20000)

    declared_income = income
    fake_income = 0

    if random.random() < 0.18:
        declared_income = income * random.randint(2, 4)
        fake_income = 1

    fake_profile = 1 if (declared_income > 200000 and exp < 2) else 0

    fraud_score = fake_income * 50 + fake_profile * 50

    users.append([
        uid, age, random.choice(cities),
        random.choice(education_levels),
        employment, exp, income, declared_income
    ])

    fraud.append([uid, fake_income, fake_profile, fraud_score])

    for _ in range(random.randint(1, 3)):
        loan_amount = random.randint(50000, 2000000)
        credit_score = random.randint(450, 900)
        interest = 9 if credit_score > 750 else 14

        loans.append([
            fake.uuid4(), uid, loan_amount,
            random.choice(["Personal", "Home", "Education"]),
            random.choice([12, 24, 36, 60]),
            interest, credit_score,
            "Approved" if credit_score > 600 else "Rejected"
        ])

    for _ in range(random.randint(1, 3)):
        transactions.append([
            fake.uuid4(), uid,
            fake.date_between(start_date="-6m", end_date="today"),
            random.randint(5000, 80000),
            random.choice(["credit", "debit"]),
            random.choice(["salary", "upi", "cash"])
        ])

# Convert to DataFrames
users_df = pd.DataFrame(users, columns=[
    "user_id","age","city","education",
    "employment_type","experience_years",
    "monthly_income","declared_income"
])

fraud_df = pd.DataFrame(fraud, columns=[
    "user_id","fake_income_flag",
    "fake_profile_flag","fraud_score"
])

loan_df = pd.DataFrame(loans, columns=[
    "loan_id","user_id","loan_amount",
    "loan_type","tenure_months",
    "interest_rate","credit_score","loan_status"
])

txn_df = pd.DataFrame(transactions, columns=[
    "txn_id","user_id","txn_date",
    "amount","txn_type","source"
])

# Save CSVs
users_df.to_csv("users.csv", index=False)
fraud_df.to_csv("fraud_labels.csv", index=False)
loan_df.to_csv("loan_applications.csv", index=False)
txn_df.to_csv("bank_transactions.csv", index=False)

print("✅ Data Generated Successfully!")
