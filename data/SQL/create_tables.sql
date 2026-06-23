CREATE TABLE branches (
    branch_id INT PRIMARY KEY,
    branch_name VARCHAR(100),
    city VARCHAR(50),
    region VARCHAR(50)
);

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    gender VARCHAR(10),
    age INT,
    city VARCHAR(50),
    income NUMERIC(12,2),
    join_date DATE,
    branch_id INT REFERENCES branches(branch_id)
);

CREATE TABLE accounts (
    account_id INT PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    account_type VARCHAR(30),
    balance NUMERIC(14,2),
    open_date DATE,
    status VARCHAR(20)
);

CREATE TABLE loans (
    loan_id INT PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    loan_type VARCHAR(50),
    loan_amount NUMERIC(14,2),
    interest_rate NUMERIC(5,2),
    loan_term_months INT,
    loan_status VARCHAR(20)
);

CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY,
    account_id INT REFERENCES accounts(account_id),
    transaction_date DATE,
    transaction_type VARCHAR(30),
    amount NUMERIC(14,2),
    channel VARCHAR(30)
);