from database import init_db
from tracker import add_transaction, view_all_transactions
from analysis import show_summary, plot_expense_by_category, plot_monthly_trends
from budget import set_budget, check_budget_alert
from report import export_monthly_csv, export_annual_csv
from report import export_monthly_pdf
from report import export_annual_pdf

def main():
    init_db()
    while True:
        print("\n Expense Tracker Menu")
        print("1. Add Transaction")
        print("2. View All Transactions")
        print("3. Show Summary")
        print("4. Expense Pie Chart")
        print("5. Monthly Trend")
        print("6. Set Monthly Budget")
        print("7. Check Budget Status")
        print("8. Export Monthly Report (CSV)")
        print("9. Export Annual Report (CSV)")
        print("10. Export Monthly Report (PDF)")
        print("11. Export Annual Report (PDF)")
        print("12. Exit")






        choice = input("Enter your choice: ")

        if choice == '1':
            date = input("Date (YYYY-MM-DD): ")
            amount = float(input("Amount: "))
            category = input("Category (e.g. Food, Transport, Salary): ")
            txn_type = input("Type (income/expense): ")
            description = input("Description: ")
            add_transaction(date, amount, category, txn_type, description)

        elif choice == '2':
            view_all_transactions()

        elif choice == '3':
            show_summary()

        elif choice == '4':
            plot_expense_by_category()

        elif choice == '5':
            plot_monthly_trends()

        elif choice == '6':
            limit = float(input("Enter monthly budget amount: ₹"))
            set_budget(limit)

        elif choice == '7':
            check_budget_alert()

        elif choice == '8':
            export_monthly_csv()

        elif choice == '9':
            export_annual_csv()

        elif choice == '10':
            export_monthly_pdf()

        elif choice == '11':
            export_annual_pdf()

        elif choice == '12':
            print("Goodbye 👋")
            break






if __name__ == "__main__":
    main()
