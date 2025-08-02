import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_NAME = "expenses.db"

def load_data():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()
    return df

def show_summary():
    df = load_data()
    total_income = df[df['type'] == 'income']['amount'].sum()
    total_expense = df[df['type'] == 'expense']['amount'].sum()
    savings = total_income - total_expense

    print(f"\n💰 Total Income: ₹{total_income}")
    print(f"🧾 Total Expense: ₹{total_expense}")
    print(f"📦 Savings: ₹{savings}")

def plot_expense_by_category():
    df = load_data()
    expense_df = df[df['type'] == 'expense']
    category_data = expense_df.groupby('category')['amount'].sum()

    category_data.plot.pie(autopct='%1.1f%%', startangle=140)
    plt.title("Expense Distribution by Category")
    plt.ylabel("")
    plt.show()

def plot_monthly_trends():
    df = load_data()
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M')
    monthly_summary = df.groupby(['month', 'type'])['amount'].sum().unstack().fillna(0)

    monthly_summary.plot(kind='bar', stacked=True)
    plt.title("Monthly Income vs Expense")
    plt.xlabel("Month")
    plt.ylabel("Amount (₹)")
    plt.show()
