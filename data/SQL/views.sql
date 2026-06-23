CREATE OR REPLACE VIEW customer_segments AS
SELECT
    customer_id,
    first_name,
    last_name,
    city,
    income,
    CASE
        WHEN income >= 80000 THEN 'Premium'
        WHEN income >= 30000 THEN 'Standard'
        ELSE 'Basic'
    END AS customer_segment
FROM customers;

CREATE OR REPLACE VIEW branch_performance AS
SELECT
    b.branch_name,
    COUNT(DISTINCT c.customer_id) AS customers,
    COUNT(DISTINCT a.account_id) AS accounts,
    ROUND(SUM(a.balance),2) AS total_deposits
FROM branches b
JOIN customers c
    ON b.branch_id = c.branch_id
JOIN accounts a
    ON c.customer_id = a.customer_id
GROUP BY b.branch_name;

CREATE OR REPLACE VIEW loan_portfolio_summary AS
SELECT
    loan_type,
    COUNT(*) AS total_loans,
    ROUND(AVG(loan_amount),2) AS avg_loan_amount,
    ROUND(SUM(loan_amount),2) AS portfolio_value
FROM loans
GROUP BY loan_type;

CREATE OR REPLACE VIEW transaction_channel_summary AS
SELECT
    channel,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS transaction_value
FROM transactions
GROUP BY channel;