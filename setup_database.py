import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="yourpassword"
)

cursor = connection.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS bank_db")
cursor.execute("USE bank_db")

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_number INT PRIMARY KEY,
    pin INT,
    name VARCHAR(100),
    balance FLOAT
)
""")

# Load dummy data
with open("accounts.txt", "r") as file:
    for line in file:
        acc, pin, name, balance = line.strip().split(",")

        cursor.execute("""
        INSERT IGNORE INTO accounts VALUES (%s,%s,%s,%s)
        """, (acc, pin, name, balance))

connection.commit()
connection.close()

print("Database setup complete.")