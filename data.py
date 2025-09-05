import os
import pandas as pd
from datetime import datetime, timedelta
from coinbase.wallet.client import Client
from coinbase_pro import RESTClient

# --- Load secrets from Streamlit ---
import streamlit as st

API_KEY = st.secrets["COINBASE_API_KEY"]
API_SECRET = st.secrets["COINBASE_API_SECRET"]
API_PASSPHRASE = st.secrets.get("COINBASE_API_PASSPHRASE", "")

# Initialize RESTClient
client = RESTClient(api_key=API_KEY, api_secret=API_SECRET, api_passphrase=API_PASSPHRASE)

# --- Fetch all products ---
def get_all_products():
    try:
        products = client.get_products()
        # Convert to list of dicts with 'id'
        return [{"id": p.id} for p in products] if products else []
    except Exception as e:
        print(f"Error fetching products: {e}")
        return []

# --- Fetch historical candles ---
def get_historical_data(product, granularity=300):
    try:
        end = datetime.utcnow()
        start = end - timedelta(days=1)  # last 1 day
        candles = client.get_candles(
            product_id=product,
            start=start.isoformat(),
            end=end.isoformat(),
            granularity=granularity
        )
        # Convert to DataFrame
        df = pd.DataFrame(candles, columns=["time", "low", "high", "open", "close", "volume"])
        df["time"] = pd.to_datetime(df["time"], unit="s")
        df.set_index("time", inplace=True)
        df.sort_index(inplace=True)
        return df
    except Exception as e:
        print(f"Error fetching historical data: {e}")
        return pd.DataFrame()

# --- Open trades stub ---
def get_open_trades():
    # Replace with real API calls when bot is live
    return [
        {"pair": "BTC-USD", "side": "buy", "size": 0.01, "price": 30000, "PnL": 50},
        {"pair": "ETH-USD", "side": "sell", "size": 0.5, "price": 2000, "PnL": -25},
    ]
