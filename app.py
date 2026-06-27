import yfinance as yf
import plotly.graph_objects as go

tickers = ["AAPL", "TSLA", "NVDA"]



for ticker in tickers:
    data = yf.Ticker(ticker) .history(period="6mo").dropna()
    data["Returns"] = data["Close"].pct_change()
    data["Cumulative"] = (1 + data["Returns"]).cumprod()

    data = data.dropna()

    fig = go.Figure()


    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Cumulative"],
        mode="lines",
        name=ticker
))

fig.update_layout(
    title=f"Cumulative Returns (6 Months) - $1 Growth Simulation",
    xaxis_title="Date",
    yaxis_title="Growth of $1"
)

fig.show(renderer="browser")