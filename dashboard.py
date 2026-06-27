import streamlit as st
import yfinance as yf

st.set_page_config(layout="wide")

st.title("Quant Trading Dashboard")

col1, col2 = st.columns(2)

tickers_input = st.text_input("Enter tickers (comma seperated)","AAPL,TSLA,NVDA")
tickers = [t.strip().upper() for t in tickers_input.split(",")]

period = st.selectbox("Select time period", ["3mo", "6mo", "1y", "2y"])

st.subheader("Cumulative Returns")

for ticker in tickers:
    data = yf.Ticker(ticker).history(period=period).dropna()

    data["Returns"] = data["Close"].pct_change().fillna(0)
    data["Cumulative"] = (1 + data["Returns"]) . cumprod()

    with col1:
        st.subheader(f"{ticker} Price")
        st.line_chart(data["Close"])
    
    with col2:
        st.subheader(f"{ticker} Growth of $1")
        st.line_chart(data["Cumulative"])
    

    

