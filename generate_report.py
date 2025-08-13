import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF
import os

# Ensure output folder exists for saving plots and PDF
os.makedirs('output', exist_ok=True)

def plot_sales_trend():
    df = pd.read_csv('output/daily_sales_with_ma.csv', parse_dates=['InvoiceDate'])

    plt.figure(figsize=(12,6))
    plt.plot(df['InvoiceDate'], df['TotalSales'], label='Daily Sales', alpha=0.6)
    plt.plot(df['InvoiceDate'], df['MovingAverage7D'], label='7-Day Moving Average', linewidth=2)
    plt.title('Daily Sales and 7-Day Moving Average')
    plt.xlabel('Date')
    plt.ylabel('Sales (£)')
    plt.legend()
    plt.tight_layout()
    plt.savefig('output/sales_trend.png')
    plt.close()

def plot_top_categories():
    df = pd.read_csv('output/category_sales.csv')
    top10 = df.nlargest(10, 'TotalSales').sort_values('TotalSales')

    plt.figure(figsize=(10,6))
    plt.barh(top10['Description'], top10['TotalSales'], color='skyblue')
    plt.title('Top 10 Product Categories by Sales')
    plt.xlabel('Total Sales (£)')
    plt.tight_layout()
    plt.savefig('output/top_categories.png')
    plt.close()

def plot_top_countries():
    df = pd.read_csv('output/country_sales.csv')
    top10 = df.nlargest(10, 'TotalSales').sort_values('TotalSales')

    plt.figure(figsize=(10,6))
    plt.barh(top10['Country'], top10['TotalSales'], color='salmon')
    plt.title('Top 10 Countries by Sales')
    plt.xlabel('Total Sales (£)')
    plt.tight_layout()
    plt.savefig('output/top_countries.png')
    plt.close()

def create_pdf_report():
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, 'E-Commerce Sales Analysis Report', ln=True, align='C')

    # Sales Trend
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, 'Sales Trend Over Time', ln=True)
    pdf.image('output/sales_trend.png', w=180)
    pdf.ln(10)

    # Top Categories
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, 'Top 10 Product Categories by Sales', ln=True)
    pdf.image('output/top_categories.png', w=180)
    pdf.ln(10)

    # Top Countries
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, 'Top 10 Countries by Sales', ln=True)
    pdf.image('output/top_countries.png', w=180)

    pdf.output('output/Sales_Report.pdf')
    print("PDF report generated at 'output/Sales_Report.pdf'.")

if __name__ == "__main__":
    plot_sales_trend()
    plot_top_categories()
    plot_top_countries()
    create_pdf_report()
