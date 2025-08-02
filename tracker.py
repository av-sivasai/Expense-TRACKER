import sqlite3

DB_NAME = "expenses.db"

def add_transaction(date, amount, category, txn_type, description):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO transactions (date, amount, category, type, description)
        VALUES (?, ?, ?, ?, ?)
    ''', (date, amount, category, txn_type, description))
    conn.commit()
    conn.close()
    print("✅ Transaction added.")

def view_all_transactions():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        print(row)
