# Corporate Expense & Reconciliation Data Warehouse 📊

## Business Problem
Corporate expense management systems (like American Express or Concur) process millions of credit card transactions daily. This project simulates a backend data engineering pipeline that automatically reconciles employee corporate card swipes with OCR-extracted receipt data to identify discrepancies, categorize spend, and detect potential fraud.

## Tech Stack
* **Database:** PostgreSQL (3NF Relational Schema)
* **Data Generation:** Python (`psycopg2`, `Faker`)
* **Analytics:** Advanced SQL (Window Functions, CTEs, Aggregations)

## The Database Architecture
1. `corporate_transactions`: The source of truth. Logs the actual credit card swipe.
2. `receipt_documents`: The simulated OCR output of an uploaded physical receipt.
3. `receipt_line_items`: Individual items parsed from the receipt for granular categorization.

## Key Analytical Queries
* **Reconciliation Engine:** Identifies discrepancies between swiped amounts and receipt totals.
* **Fraud Detection:** Uses Window Functions to flag duplicate identical transactions by the same user on the same day.
* **Spend Analytics:** Aggregates line-item data to provide a dashboard-ready view of company spending by category.
