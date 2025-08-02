
import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "expenses.db"

def set_budget(limit):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    current_month = datetime.now().strftime("%Y-%m")
    cursor.execute("REPLACE INTO budget (month, budget_limit) VALUES (?, ?)", (current_month, limit))

    conn.commit()
    conn.close()
    print(f"✅ Budget of ₹{limit} set for {current_month}")

def check_budget_alert():
    from analysis import load_data
    df = load_data()

    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M').astype(str)

    current_month = datetime.now().strftime("%Y-%m")
    monthly_expense = df[(df['type'] == 'expense') & (df['month'] == current_month)]['amount'].sum()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT budget_limit FROM budget WHERE month = ?", (current_month,))
    result = cursor.fetchone()
    conn.close()

    if result:
        limit = result[0]
        if monthly_expense > limit:
            print(f"🚨 ALERT: Monthly expense ₹{monthly_expense} has exceeded your budget ₹{limit}!")
        else:
            print(f"🟢 You are within budget. Spent ₹{monthly_expense} out of ₹{limit}")
    else:
        print("⚠️ No budget set for this month. Use the menu to set one.")
