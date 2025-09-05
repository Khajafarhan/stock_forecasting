import yfinance as yf
import pandas as pd
import os

def download_stock_data(ticker, start_date, end_date):
    """
    Download historical stock data from Yahoo Finance
    """
    print(f"Downloading data for {ticker} from {start_date} to {end_date}")
    data = yf.download(ticker, start=start_date, end=end_date)
    return data

# Main execution
if __name__ == "__main__":
    # Configuration
    ticker = "AAPL"  # You can change this to any stock symbol
    start_date = "2015-01-01"
    end_date = "2023-12-31"
    
    # Download data
    stock_data = download_stock_data(ticker, start_date, end_date)
    
    # Save to CSV
    data_dir = "data"
    os.makedirs(data_dir, exist_ok=True)
    file_path = os.path.join(data_dir, f"{ticker}_stock_data.csv")
    stock_data.to_csv(file_path)
    
    print(f"Data saved to {file_path}")
    print(f"Data shape: {stock_data.shape}")
    print("\nFirst few rows:")
    print(stock_data.head())