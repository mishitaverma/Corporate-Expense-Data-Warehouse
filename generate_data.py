import psycopg2
from faker import Faker
import random

# Initialize Faker
fake = Faker()

# Connect to your new database
try:
    conn = psycopg2.connect(
        dbname="enterprise_expense_dw",
        user="mishitaverma",
        host="localhost",
        port="5432"
    )
    cur = conn.cursor()
    print("Connected to database successfully!")

    # 1. Generate Corporate Transactions
    print("Generating corporate transactions...")
    for _ in range(500): 
        cardholder = fake.name()
        merchant = fake.company()
        txn_date = fake.date_between(start_date='-1y', end_date='today')
        amount = round(random.uniform(15.00, 2500.00), 2)
        
        cur.execute("""
            INSERT INTO corporate_transactions (cardholder_id, merchant_name, transaction_date, swipe_amount)
            VALUES (%s, %s, %s, %s) RETURNING transaction_id;
        """, (cardholder, merchant, txn_date, amount))
        
        transaction_id = cur.fetchone()[0]

        # 2. Generate Corresponding Receipt Documents 
        extracted_total = amount if random.random() > 0.10 else amount - round(random.uniform(1.0, 50.0), 2)
        tax = round(extracted_total * 0.08, 2)
        
        # FIXED: Added transaction_id to the tuple below
        cur.execute("""
            INSERT INTO receipt_documents (transaction_id, vendor_name, receipt_date, extracted_tax, extracted_total)
            VALUES (%s, %s, %s, %s, %s) RETURNING receipt_id;
        """, (transaction_id, merchant, txn_date, tax, extracted_total))
        
        receipt_id = cur.fetchone()[0]

        # 3. Generate Line Items for that Receipt
        categories = ['Travel', 'Meals', 'Office Supplies', 'Software', 'Hardware']
        num_items = random.randint(1, 4)
        
        for _ in range(num_items):
            item_desc = fake.catch_phrase()
            qty = random.randint(1, 3)
            unit_price = round(extracted_total / num_items / qty, 2)
            line_total = qty * unit_price
            category = random.choice(categories)
            
            cur.execute("""
                INSERT INTO receipt_line_items (receipt_id, item_description, quantity, unit_price, line_total, predicted_category)
                VALUES (%s, %s, %s, %s, %s, %s);
            """, (receipt_id, item_desc, qty, unit_price, line_total, category))

    conn.commit()
    print("Successfully injected 500 rows of mock data!")

except Exception as e:
    print(f"An error occurred: {e}")
finally:
    if conn:
        cur.close()
        conn.close()
