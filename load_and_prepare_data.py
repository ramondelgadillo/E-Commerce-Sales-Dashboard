import pandas as pd
import os

def load_and_prepare_data(file_path='data/online_retail_II.xlsx'):
    # Check if the file exists
    if not os.path.exists(file_path):
        print(f"ERROR: File not found at '{file_path}'. Please download and place the Excel file in the data/ folder.")
        return

    # Read both sheets and concatenate them
    print("Loading Excel sheets...")
    sheet1 = pd.read_excel(file_path, sheet_name='Year 2009-2010')
    sheet2 = pd.read_excel(file_path, sheet_name='Year 2010-2011')

    df = pd.concat([sheet1, sheet2], ignore_index=True)
    print(f"Loaded data shape (combined): {df.shape}")

    # Clean column names (strip spaces)
    df.columns = df.columns.str.strip()
    print("Columns after stripping spaces:")
    print(df.columns.tolist())

    # Drop duplicate rows
    df = df.drop_duplicates()

    # Remove cancellations (Invoice codes starting with 'C')
    df = df[~df['Invoice'].astype(str).str.startswith('C')]

    # Drop rows with missing Customer ID or Description
    df = df.dropna(subset=['Customer ID', 'Description'])

    # Convert 'InvoiceDate' to datetime
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Remove rows with non-positive Quantity or Price
    df = df[(df['Quantity'] > 0) & (df['Price'] > 0)]

    # Calculate total sales per line item
    df['TotalSales'] = df['Quantity'] * df['Price']

    # Extract Year, Month, Day from InvoiceDate
    df['Year'] = df['InvoiceDate'].dt.year
    df['Month'] = df['InvoiceDate'].dt.month
    df['Day'] = df['InvoiceDate'].dt.day

    # Ensure output folder exists
    os.makedirs('output', exist_ok=True)

    # Save cleaned data to CSV
    output_path = 'output/cleaned_online_retail_II.csv'
    df.to_csv(output_path, index=False)
    print(f"Data cleaned and saved to '{output_path}'. Shape after cleaning: {df.shape}")

if __name__ == "__main__":
    load_and_prepare_data()
