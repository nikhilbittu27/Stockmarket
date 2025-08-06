import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objs as go
from datetime import datetime, timedelta

# Set the page layout
st.set_page_config(page_title="Real-Time Stock Dashboard", layout="wide")

# Title
st.title("📈 Real-Time Stock Market Dashboard")

# Sidebar for user input
st.sidebar.header("Stock Selection")
selected_stock = st.sidebar.text_input("Enter Stock Ticker (e.g., AAPL, GOOGL, TSLA)", "AAPL")

# Date range selection
st.sidebar.header("Date Range")
start_date = st.sidebar.date_input("Start Date", datetime.now() - timedelta(days=30))
end_date = st.sidebar.date_input("End Date", datetime.now())

# Fetch data function
@st.cache_data(ttl=60)  # Cache for 1 min
def load_stock_data(ticker, start, end):
    stock = yf.Ticker(ticker)
    df = stock.history(start=start, end=end)
    df.reset_index(inplace=True)
    return df

# Load data
data = load_stock_data(selected_stock.upper(), start_date, end_date)

# Check if data is empty
if data.empty:
    st.error("No data found. Please check the stock ticker or date range.")
else:
    # Show stock data
    st.subheader(f"Stock Data for {selected_stock.upper()}")

    # Plot price chart
    fig_price = go.Figure()
    fig_price.add_trace(go.Scatter(x=data['Date'], y=data['Close'], mode='lines', name='Close Price'))
    fig_price.update_layout(title='Closing Price Over Time', xaxis_title='Date', yaxis_title='Price (USD)', height=500)
    st.plotly_chart(fig_price, use_container_width=True)

    # Calculate Moving Averages
    data['MA20'] = data['Close'].rolling(window=20).mean()
    data['MA50'] = data['Close'].rolling(window=50).mean()

    # Plot Moving Averages
    fig_ma = go.Figure()
    fig_ma.add_trace(go.Scatter(x=data['Date'], y=data['Close'], name='Close Price'))
    fig_ma.add_trace(go.Scatter(x=data['Date'], y=data['MA20'], name='20-Day MA'))
    fig_ma.add_trace(go.Scatter(x=data['Date'], y=data['MA50'], name='50-Day MA'))
    fig_ma.update_layout(title="Moving Averages", xaxis_title="Date", yaxis_title="Price", height=500)
    st.plotly_chart(fig_ma, use_container_width=True)

    # Show raw data option
    if st.checkbox("Show Raw Data"):
        st.write(data.tail(10))
