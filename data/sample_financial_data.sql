-- Sample Financial Data for Testing
-- This file contains sample data for testing the Financial Report Agentic AI

-- Create tables
CREATE TABLE IF NOT EXISTS companies (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    founded_year INTEGER,
    headquarters VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS financial_statements (
    id SERIAL PRIMARY KEY,
    company_id INTEGER REFERENCES companies(id),
    statement_type VARCHAR(50) NOT NULL, -- 'income_statement', 'balance_sheet', 'cash_flow'
    period_start DATE NOT NULL,
    period_end DATE NOT NULL,
    currency VARCHAR(3) DEFAULT 'USD',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS financial_metrics (
    id SERIAL PRIMARY KEY,
    statement_id INTEGER REFERENCES financial_statements(id),
    metric_name VARCHAR(100) NOT NULL,
    metric_value DECIMAL(15,2) NOT NULL,
    metric_unit VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample companies
INSERT INTO companies (name, industry, founded_year, headquarters) VALUES
('TechCorp Inc', 'Technology', 2010, 'San Francisco, CA'),
('FinanceFlow Ltd', 'Financial Services', 2005, 'New York, NY'),
('RetailMax Corp', 'Retail', 1995, 'Chicago, IL'),
('HealthTech Solutions', 'Healthcare Technology', 2018, 'Boston, MA'),
('GreenEnergy Co', 'Renewable Energy', 2012, 'Austin, TX');

-- Insert sample financial statements
INSERT INTO financial_statements (company_id, statement_type, period_start, period_end, currency) VALUES
-- TechCorp Inc - Q1 2024
(1, 'income_statement', '2024-01-01', '2024-03-31', 'USD'),
(1, 'balance_sheet', '2024-01-01', '2024-03-31', 'USD'),
(1, 'cash_flow', '2024-01-01', '2024-03-31', 'USD'),
-- TechCorp Inc - Q2 2024
(1, 'income_statement', '2024-04-01', '2024-06-30', 'USD'),
(1, 'balance_sheet', '2024-04-01', '2024-06-30', 'USD'),
(1, 'cash_flow', '2024-04-01', '2024-06-30', 'USD'),
-- FinanceFlow Ltd - Q1 2024
(2, 'income_statement', '2024-01-01', '2024-03-31', 'USD'),
(2, 'balance_sheet', '2024-01-01', '2024-03-31', 'USD'),
(2, 'cash_flow', '2024-01-01', '2024-03-31', 'USD'),
-- RetailMax Corp - Q1 2024
(3, 'income_statement', '2024-01-01', '2024-03-31', 'USD'),
(3, 'balance_sheet', '2024-01-01', '2024-03-31', 'USD'),
(3, 'cash_flow', '2024-01-01', '2024-03-31', 'USD');

-- Insert sample financial metrics
-- TechCorp Inc Q1 2024 Income Statement
INSERT INTO financial_metrics (statement_id, metric_name, metric_value, metric_unit) VALUES
(1, 'revenue', 15000000.00, 'USD'),
(1, 'cost_of_goods_sold', 6000000.00, 'USD'),
(1, 'gross_profit', 9000000.00, 'USD'),
(1, 'operating_expenses', 4500000.00, 'USD'),
(1, 'operating_income', 4500000.00, 'USD'),
(1, 'interest_expense', 200000.00, 'USD'),
(1, 'net_income', 3800000.00, 'USD');

-- TechCorp Inc Q1 2024 Balance Sheet
INSERT INTO financial_metrics (statement_id, metric_name, metric_value, metric_unit) VALUES
(2, 'total_assets', 50000000.00, 'USD'),
(2, 'current_assets', 20000000.00, 'USD'),
(2, 'fixed_assets', 25000000.00, 'USD'),
(2, 'total_liabilities', 15000000.00, 'USD'),
(2, 'current_liabilities', 8000000.00, 'USD'),
(2, 'long_term_debt', 7000000.00, 'USD'),
(2, 'total_equity', 35000000.00, 'USD');

-- TechCorp Inc Q1 2024 Cash Flow
INSERT INTO financial_metrics (statement_id, metric_name, metric_value, metric_unit) VALUES
(3, 'operating_cash_flow', 4200000.00, 'USD'),
(3, 'investing_cash_flow', -2000000.00, 'USD'),
(3, 'financing_cash_flow', -500000.00, 'USD'),
(3, 'net_cash_flow', 1700000.00, 'USD');

-- TechCorp Inc Q2 2024 Income Statement
INSERT INTO financial_metrics (statement_id, metric_name, metric_value, metric_unit) VALUES
(4, 'revenue', 18000000.00, 'USD'),
(4, 'cost_of_goods_sold', 7200000.00, 'USD'),
(4, 'gross_profit', 10800000.00, 'USD'),
(4, 'operating_expenses', 5400000.00, 'USD'),
(4, 'operating_income', 5400000.00, 'USD'),
(4, 'interest_expense', 180000.00, 'USD'),
(4, 'net_income', 4800000.00, 'USD');

-- FinanceFlow Ltd Q1 2024 Income Statement
INSERT INTO financial_metrics (statement_id, metric_name, metric_value, metric_unit) VALUES
(7, 'revenue', 25000000.00, 'USD'),
(7, 'cost_of_goods_sold', 8000000.00, 'USD'),
(7, 'gross_profit', 17000000.00, 'USD'),
(7, 'operating_expenses', 10000000.00, 'USD'),
(7, 'operating_income', 7000000.00, 'USD'),
(7, 'interest_expense', 500000.00, 'USD'),
(7, 'net_income', 5800000.00, 'USD');

-- RetailMax Corp Q1 2024 Income Statement
INSERT INTO financial_metrics (statement_id, metric_name, metric_value, metric_unit) VALUES
(10, 'revenue', 12000000.00, 'USD'),
(10, 'cost_of_goods_sold', 7200000.00, 'USD'),
(10, 'gross_profit', 4800000.00, 'USD'),
(10, 'operating_expenses', 3600000.00, 'USD'),
(10, 'operating_income', 1200000.00, 'USD'),
(10, 'interest_expense', 300000.00, 'USD'),
(10, 'net_income', 800000.00, 'USD');

-- Create indexes for better performance
CREATE INDEX IF NOT EXISTS idx_financial_statements_company_id ON financial_statements(company_id);
CREATE INDEX IF NOT EXISTS idx_financial_statements_period ON financial_statements(period_start, period_end);
CREATE INDEX IF NOT EXISTS idx_financial_metrics_statement_id ON financial_metrics(statement_id);
CREATE INDEX IF NOT EXISTS idx_financial_metrics_name ON financial_metrics(metric_name);
