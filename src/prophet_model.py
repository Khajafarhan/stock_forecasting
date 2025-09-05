import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from prophet import Prophet
from sklearn.metrics import mean_squared_error, mean_absolute_error
import math
import os

def run_prophet_forecast(ticker="AAPL"):
    # Load data
    file_path = f"data/{ticker}_stock_data.csv"
    stock_data = pd.read_csv(file_path, index_col='Date', parse_dates=True)
    
    # Prepare data for Prophet
    close_prices = stock_data['Close'].dropna()
    train_size = int(len(close_prices) * 0.8)
    


    # Prepare data for Prophet
    prophet_data = stock_data[['Close']].reset_index()
    prophet_data.columns = ['ds', 'y']

# Split into train and test
    prophet_train = prophet_data.iloc[:train_size]
    prophet_test = prophet_data.iloc[train_size:]

# Create and fit Prophet model
    prophet_model = Prophet(
    daily_seasonality=False,
    weekly_seasonality=True,
    yearly_seasonality=True,
    changepoint_prior_scale=0.05
    )
    prophet_model.add_country_holidays(country_name='US')
    prophet_model.fit(prophet_train)

    # Create future dataframe for forecasting
    future = prophet_model.make_future_dataframe(periods=len(prophet_test))

    # Forecast
    prophet_forecast = prophet_model.predict(future)

    # Extract the forecast for the test period
    prophet_test_forecast = prophet_forecast.iloc[train_size:][['ds', 'yhat', 'yhat_lower', 'yhat_upper']]

    # Calculate evaluation metrics
    prophet_mse = mean_squared_error(prophet_test['y'], prophet_test_forecast['yhat'])
    prophet_rmse = math.sqrt(prophet_mse)
    prophet_mae = mean_absolute_error(prophet_test['y'], prophet_test_forecast['yhat'])

    print(f'Prophet MSE: {prophet_mse}')
    print(f'Prophet RMSE: {prophet_rmse}')
    print(f'Prophet MAE: {prophet_mae}')

    # Plot components
    prophet_model.plot_components(prophet_forecast)
    plt.show()

# Plot forecast
    fig = prophet_model.plot(prophet_forecast)
    plt.plot(prophet_test['ds'], prophet_test['y'], label='Actual', color='red')
    plt.title(f'{ticker} Stock Price Forecast with Prophet')
    plt.legend()
    plt.show()
    return prophet_mse, prophet_rmse, prophet_mae

if __name__ == "__main__":
    run_prophet_forecast()