import sqlite3

def init_db():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            amount REAL,
            category TEXT,
            type TEXT CHECK(type IN ('income', 'expense')),
            description TEXT
        )
    ''')
    # Create budget table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS budget (
        month TEXT PRIMARY KEY,
        budget_limit REAL
    )
""")


    conn.commit()
    conn.close()
