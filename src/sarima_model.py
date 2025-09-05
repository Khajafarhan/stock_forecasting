import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_squared_error, mean_absolute_error
import math
import os

def run_sarima_forecast(ticker="AAPL"):
    # Load data
    file_path = f"data/{ticker}_stock_data.csv"
    df = pd.read_csv(file_path, index_col='Date', parse_dates=True)
    
    # Prepare data for SARIMA
    close_prices = df['Close'].dropna()
    train_size = int(len(close_prices) * 0.8)
    train, test = close_prices[0:train_size], close_prices[train_size:]

# Fit SARIMA model (example parameters)
    sarima_model = SARIMAX(train, 
                      order=(1, 1, 1), 
                      seasonal_order=(1, 1, 1, 12))
    sarima_model_fit = sarima_model.fit(disp=False)

# Summary of the model
    print(sarima_model_fit.summary())

# Forecast
    sarima_forecast = sarima_model_fit.forecast(steps=len(test))

# Calculate evaluation metrics
    sarima_mse = mean_squared_error(test, sarima_forecast)
    sarima_rmse = math.sqrt(sarima_mse)
    sarima_mae = mean_absolute_error(test, sarima_forecast)

    print(f'SARIMA MSE: {sarima_mse}')
    print(f'SARIMA RMSE: {sarima_rmse}')
    print(f'SARIMA MAE: {sarima_mae}')

# Plot results
    plt.figure(figsize=(12, 6))
    plt.plot(train.index, train, label='Training Data')
    plt.plot(test.index, test, label='Actual Price')
    forecast_index = test.index  # Define forecast_index to match test set
    plt.plot(forecast_index, sarima_forecast, label='SARIMA Forecast', color='green')
    plt.title(f'{ticker} Stock Price Forecast with SARIMA')
    plt.xlabel('Date')
    plt.ylabel('Price ($)')
    plt.legend()
    plt.show()
    return sarima_mse, sarima_rmse, sarima_mae

if __name__ == "__main__":
    run_sarima_forecast()