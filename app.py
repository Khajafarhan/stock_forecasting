import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

st.title('Stock Market Time Series Analysis')
st.sidebar.header('User Input Parameters')

def get_input():
    ticker = st.sidebar.text_input('Ticker Symbol', 'AAPL')
    start_date = st.sidebar.text_input('Start Date', '2015-01-01')
    end_date = st.sidebar.text_input('End Date', '2023-12-31')
    return ticker, start_date, end_date

ticker, start_date, end_date = get_input()

# Download data
data = yf.download(ticker, start=start_date, end=end_date)

# Display data
st.subheader('Raw Data')
st.write(data.tail())

# Display closing price
st.subheader('Closing Price')
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(data['Close'])
ax.set_title(f'{ticker} Closing Price')
ax.set_xlabel('Date')
ax.set_ylabel('Price ($)')
st.pyplot(fig)

# Display moving averages
st.subheader('Moving Averages')
data['MA_50'] = data['Close'].rolling(window=50).mean()
data['MA_200'] = data['Close'].rolling(window=200).mean()

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(data['Close'], label='Close Price')
ax.plot(data['MA_50'], label='50-day MA')
ax.plot(data['MA_200'], label='200-day MA')
ax.set_title(f'{ticker} Moving Averages')
ax.set_xlabel('Date')
ax.set_ylabel('Price ($)')
ax.legend()
st.pyplot(fig)