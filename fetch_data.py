import yfinance as yf
import pandas as pd

ticker_symbol = "^NSEBANK"  # Bank Nifty
start_date = "2023-01-01"
end_date = "2025-07-15"
output_file = r"C:\Users\asus\Desktop\STOCK AUTOMATION\banknifty_close2.csv"  

# Download data
data = yf.download(ticker_symbol, start=start_date, end=end_date)

if data.empty:
    raise ValueError("No data fetched. Check ticker or date range.")

# format
data.reset_index(inplace=True)
data['Date'] = data['Date'].dt.strftime('%d-%m-%Y')


data = data[['Date', 'Close']]


data.to_csv(output_file, index=False)

print(f"Data saved successfully to {output_file}")
print(data.tail())
