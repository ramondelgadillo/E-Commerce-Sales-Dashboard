import pandas as pd

def sales_analysis(cleaned_data_path='output/cleaned_online_retail_II.csv'):
    # Load cleaned data with parsed dates
    df = pd.read_csv(cleaned_data_path, parse_dates=['InvoiceDate'])

    # Aggregate total sales by product description (top-selling items)
    category_sales = (
        df.groupby('Description')['TotalSales']
          .sum()
          .sort_values(ascending=False)
          .reset_index()
    )
    category_sales.to_csv('output/category_sales.csv', index=False)

    # Aggregate total sales by country
    country_sales = (
        df.groupby('Country')['TotalSales']
          .sum()
          .sort_values(ascending=False)
          .reset_index()
    )
    country_sales.to_csv('output/country_sales.csv', index=False)

    # Aggregate total sales by year and month
    monthly_sales = (
        df.groupby(['Year', 'Month'])['TotalSales']
          .sum()
          .reset_index()
          .sort_values(by=['Year', 'Month'])
    )
    monthly_sales.to_csv('output/monthly_sales.csv', index=False)

    # Prepare daily sales for moving average calculation
    daily_sales = (
        df.groupby('InvoiceDate')['TotalSales']
          .sum()
          .reset_index()
          .sort_values('InvoiceDate')
    )

    # Calculate 7-day moving average
    daily_sales['MovingAverage7D'] = daily_sales['TotalSales'].rolling(window=7).mean()

    # Save daily sales with moving average
    daily_sales.to_csv('output/daily_sales_with_ma.csv', index=False)

    print("Sales analysis complete. Output saved in 'output/' folder.")

if __name__ == "__main__":
    sales_analysis()
