# End-to-End Banking Analytics Platform

## Overview

This project demonstrates the development of an end-to-end banking analytics solution using Python, PostgreSQL (Supabase), SQL, and Power BI.

The project simulates a real-world banking environment by generating synthetic banking data, storing it in a relational database, performing analytical SQL queries, and building a business intelligence model for executive reporting.

---

## Technologies

* Python
* Pandas
* Faker
* PostgreSQL (Supabase)
* SQL
* Power BI
* DAX

---

## Dataset

The platform contains:

* 10,000 Customers
* 12,432 Accounts
* 3,397 Loans
* 313,000+ Transactions
* 10 Bank Branches

---

## Database Schema

Tables:

* Customers
* Accounts
* Loans
* Transactions
* Branches

Relationships:

Branches → Customers → Accounts → Transactions

Customers → Loans

---

## Key Analytics

### Customer Analytics

* Customer segmentation
* Income analysis
* Geographic distribution

### Branch Performance

* Customers per branch
* Deposits per branch
* Account distribution

### Loan Portfolio Analysis

* Portfolio value by loan type
* Average loan amount
* Loan status distribution

### Transaction Analytics

* Transactions by channel
* Transaction value analysis
* Transaction volume trends

---

## Power BI Dashboard

The dashboard includes:

* Total Customers
* Total Accounts
* Total Loans
* Total Transactions
* Total Deposits
* Deposits by Branch
* Loan Portfolio Analysis

---

## Project Workflow

Python Data Generation → PostgreSQL Database → SQL Analytics → Power BI Dashboard

---

## Author

Mostafa Wael
