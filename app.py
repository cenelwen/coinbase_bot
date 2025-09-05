import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from data import get_all_products, get_historical_data, get_open_trades

st.set_page_config(page_title="Coinbase Multi-Coin Bot", layout="wide")

# --- Sidebar Controls ---
st.sidebar.header("Bot Settings")
go_live = st.sidebar.checkbox("Go Live (Enable Trading)", value=False)
fund_amount = st.sidebar.number_input("Fund Amount ($)", value=50.0, step=10.0)
threshold = st.sidebar.number_input("Threshold (%)", value=0.2, step=0.1)

# --- Granularity mapping ---
granularity_mapping = {
    "1m": 60,
    "5m": 300,
    "15m": 900,
    "30m": 1800,
    "1h": 3600,
    "2h": 7200,
    "4h": 14400,
    "6h": 21600,
    "1d": 86400
}

# --- Fetch products ---
try:
    products = get_all_products()
    product_ids = [p["id"] for p in products] if products else ["BTC-USD"]
except Exception as e:
    st.error(f"Error fetching products: {e}")
    product_ids = ["BTC-USD"]

selected_product = st.selectbox("Select Coin Pair", product_ids)

# --- Timeframe selector ---
selected_timeframe = st.selectbox("Select Timeframe", list(granularity_mapping.keys()))
granularity = granularity_mapping[selected_timeframe]

# --- Fetch historical data ---
try:
    df = get_historical_data(product=selected_product, granularity=granularity)
except Exception as e:
    st.error(f"Error fetching historical data: {e}")
    df = pd.DataFrame()

# --- Plot Candlestick with MACD & RSI ---
if not df.empty:
    # MACD
    df["EMA12"] = df["close"].ewm(span=12, adjust=False).mean()
    df["EMA26"] = df["close"].ewm(span=26, adjust=False).mean()
    df["MACD"] = df["EMA12"] - df["EMA26"]
    df["Signal"] = df["MACD"].ewm(span=9, adjust=False).mean()

    # RSI
    delta = df["close"].diff()
    gain = delta.clip(lower=0)
    loss = -1 * delta.clip(upper=0)
    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()
    rs = avg_gain / avg_loss
    df["RSI"] = 100 - (100 / (1 + rs))

    fig = go.Figure()

    # Candlestick
    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df["open"], high=df["high"],
        low=df["low"], close=df["close"],
        name="Candles"
    ))

    # MACD
    fig.add_trace(go.Scatter(x=df.index, y=df["MACD"], line=dict(color="blue", width=1), name="MACD"))
    fig.add_trace(go.Scatter(x=df.index, y=df["Signal"], line=dict(color="red", width=1), name="Signal"))

    # RSI
    fig.add_trace(go.Scatter(x=df.index, y=df["RSI"], line=dict(color="green", width=1), name="RSI", yaxis="y2"))

    # Layout
    fig.update_layout(
        yaxis=dict(title="Price"),
        yaxis2=dict(title="RSI", overlaying="y", side="right"),
        xaxis_rangeslider_visible=False,
        height=600,
        margin=dict(l=50, r=50, t=50, b=50)
    )

    st.plotly_chart(fig, use_container_width=True)

# --- Open Trades Panel ---
st.subheader("Open Trades")
try:
    trades = get_open_trades() if go_live else []
    if trades:
        trades_df = pd.DataFrame(trades)
        st.dataframe(trades_df)
    else:
        st.info("No open trades or bot not live.")
except Exception as e:
    st.error(f"Error fetching open trades: {e}")
