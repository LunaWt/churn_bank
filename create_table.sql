CREATE TABLE bank_churn (
    customer_id INTEGER,
    credit_score INTEGER,
    country TEXT,
    gender TEXT,
    age INTEGER,
    tenure INTEGER,
    balance DECIMAL(12,2),
    products_number INTEGER,
    credit_card INTEGER,
    active_member INTEGER,
    estimated_salary DECIMAL(12, 2),
    churn BOOLEAN
);