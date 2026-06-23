SELECT COUNT(*) AS total_customers FROM customers;

SELECT COUNT(*) AS total_accounts FROM accounts;

SELECT COUNT(*) AS total_loans FROM loans;

SELECT COUNT(*) AS total_transactions FROM transactions;

SELECT ROUND(SUM(balance),2) AS total_deposits
FROM accounts;

SELECT
    b.branch_name,
    COUNT(c.customer_id) AS customer_count
FROM branches b
JOIN customers c
    ON b.branch_id = c.branch_id
GROUP BY b.branch_name
ORDER BY customer_count DESC;

SELECT
    b.branch_name,
    ROUND(SUM(a.balance),2) AS total_deposits
FROM branches b
JOIN customers c
    ON b.branch_id = c.branch_id
JOIN accounts a
    ON c.customer_id = a.customer_id
GROUP BY b.branch_name
ORDER BY total_deposits DESC;

SELECT
    loan_type,
    COUNT(*) AS total_loans,
    ROUND(SUM(loan_amount),2) AS portfolio_value
FROM loans
GROUP BY loan_type
ORDER BY portfolio_value DESC;

SELECT
    channel,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount),2) AS transaction_value
FROM transactions
GROUP BY channel
ORDER BY transaction_value DESC;