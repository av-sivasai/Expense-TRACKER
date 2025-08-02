import pandas as pd
from datetime import datetime
from analysis import load_data
from fpdf import FPDF

def export_monthly_csv():
    df = load_data()
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M').astype(str)

    current_month = datetime.now().strftime("%Y-%m")
    month_df = df[df['month'] == current_month]

    if month_df.empty:
        print(f"⚠️ No data for {current_month}")
        return

    filename = f"monthly_report_{current_month}.csv"
    month_df.to_csv(filename, index=False)
    print(f"✅ Monthly report saved as {filename}")

def export_annual_csv():
    df = load_data()
    df['date'] = pd.to_datetime(df['date'])
    df['year'] = df['date'].dt.year

    current_year = datetime.now().year
    year_df = df[df['year'] == current_year]

    if year_df.empty:
        print(f"⚠️ No data for year {current_year}")
        return

    filename = f"annual_report_{current_year}.csv"
    year_df.to_csv(filename, index=False)
    print(f"✅ Annual report saved as {filename}")

def export_monthly_pdf():
    df = load_data()
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.to_period('M').astype(str)
    current_month = datetime.now().strftime("%Y-%m")
    month_df = df[df['month'] == current_month]

    if month_df.empty:
        print(f"⚠️ No data for {current_month}")
        return

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Monthly Expense Report - {current_month}", ln=True, align="C")
    pdf.ln(10)

    # Add column headers
    pdf.set_font("Arial", "B", 10)
    pdf.cell(30, 10, "Date", 1)
    pdf.cell(40, 10, "Category", 1)
    pdf.cell(30, 10, "Type", 1)
    pdf.cell(30, 10, "Amount", 1)
    pdf.ln()

    # Add table rows
    pdf.set_font("Arial", "", 10)
    for _, row in month_df.iterrows():
        pdf.cell(30, 10, str(row['date'].date()), 1)
        pdf.cell(40, 10, row['category'], 1)
        pdf.cell(30, 10, row['type'], 1)
        pdf.cell(30, 10, f"{row['amount']}", 1)
        pdf.ln()

    filename = f"monthly_report_{current_month}.pdf"
    pdf.output(filename)
    print(f"✅ PDF report saved as {filename}")

def export_annual_pdf():
    df = load_data()
    df['date'] = pd.to_datetime(df['date'])
    df['year'] = df['date'].dt.year
    current_year = datetime.now().year
    year_df = df[df['year'] == current_year]

    if year_df.empty:
        print(f"⚠️ No data for year {current_year}")
        return

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Annual Expense Report - {current_year}", ln=True, align="C")
    pdf.ln(10)

    # Add column headers
    pdf.set_font("Arial", "B", 10)
    pdf.cell(30, 10, "Date", 1)
    pdf.cell(40, 10, "Category", 1)
    pdf.cell(30, 10, "Type", 1)
    pdf.cell(30, 10, "Amount", 1)
    pdf.ln()

    # Add table rows
    pdf.set_font("Arial", "", 10)
    for _, row in year_df.iterrows():
        pdf.cell(30, 10, str(row['date'].date()), 1)
        pdf.cell(40, 10, row['category'], 1)
        pdf.cell(30, 10, row['type'], 1)
        pdf.cell(30, 10, f"{row['amount']}", 1)
        pdf.ln()

    filename = f"annual_report_{current_year}.pdf"
    pdf.output(filename)
    print(f"✅ PDF annual report saved as {filename}")
