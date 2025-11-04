import pandas as pd
import sqlite3

# Step 1: Read the CSV file
df = pd.read_csv("customers.csv")

# Step 2: Connect to SQLite (creates a local database file)
conn = sqlite3.connect("customer_data.db")
cursor = conn.cursor()

# Step 3: Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS Customer (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT,
    customer_email TEXT,
    customer_address TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Product (
    product_id TEXT PRIMARY KEY,
    product_name TEXT,
    product_price REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT,
    order_date TEXT,
    FOREIGN KEY(customer_id) REFERENCES Customer(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Order_Details (
    order_id TEXT,
    product_id TEXT,
    quantity INTEGER,
    FOREIGN KEY(order_id) REFERENCES Orders(order_id),
    FOREIGN KEY(product_id) REFERENCES Product(product_id)
)
""")

# Step 4: Insert data
for _, row in df.iterrows():
    cursor.execute("""
    INSERT OR IGNORE INTO Customer VALUES (?, ?, ?, ?)
    """, (row['Customer ID'], row['Customer Name'], row['Customer Email'], row['Customer Address']))

    cursor.execute("""
    INSERT OR IGNORE INTO Product VALUES (?, ?, ?)
    """, (row['Product ID'], row['Product Name'], row['Product Price']))

    cursor.execute("""
    INSERT OR IGNORE INTO Orders VALUES (?, ?, ?)
    """, (row['Order ID'], row['Customer ID'], row['Order Date']))

    cursor.execute("""
    INSERT INTO Order_Details VALUES (?, ?, ?)
    """, (row['Order ID'], row['Product ID'], row['Quantity']))

conn.commit()
print(" yes Data inserted successfully into SQLite database!")

# Step 5: Fetch data for specific customer and date
customer_id = 'C101'
date = '2025-10-03'

query = """
SELECT 
    c.customer_name,
    c.customer_email,
    o.order_id,
    o.order_date,
    p.product_name,
    od.quantity,
    p.product_price
FROM Customer c
JOIN Orders o ON c.customer_id = o.customer_id
JOIN Order_Details od ON o.order_id = od.order_id
JOIN Product p ON od.product_id = p.product_id
WHERE c.customer_id = ? AND o.order_date = ?
"""

results = cursor.execute(query, (customer_id, date)).fetchall()

print(f"\n Orders for {customer_id} on {date}:")
for row in results:
    print(row)

conn.close()
