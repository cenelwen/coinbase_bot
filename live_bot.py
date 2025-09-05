import time
from data import get_all_products, get_historical_data, get_open_trades
from coinbase.rest import RESTClient

# Initialize REST client
client = RESTClient(api_key=API_KEY, api_secret=API_SECRET)

# Parameters
FUND_AMOUNT = 50
SIGNAL_THRESHOLD = 0.2  # percent
TIMEFRAME = 60  # seconds per candle
GO_LIVE = True  # toggle for live trading

def analyze_and_trade(product_id):
    """Simple placeholder for trading logic."""
    candles = get_historical_data(product_id, granularity=TIMEFRAME)
    if candles.empty:
        print(f"No data for {product_id}. Skipping.")
        return

    # Simple example logic: Buy if last candle rose more than threshold
    last_close = candles['close'].iloc[-1]
    prev_close = candles['close'].iloc[-2]
    pct_change = (last_close - prev_close) / prev_close * 100

    if pct_change >= SIGNAL_THRESHOLD:
        print(f"[{product_id}] Signal detected: {pct_change:.2f}% increase")
        if GO_LIVE:
            # Example order (replace with real order code)
            print(f"[{product_id}] Placing buy order for ${FUND_AMOUNT}")
    else:
        print(f"[{product_id}] No trade signal ({pct_change:.2f}%).")

def main_loop():
    """Main scanning loop."""
    products = get_all_products()
    print(f"Scanning {len(products)} products...")
    
    while True:
        for product_id in products:
            analyze_and_trade(product_id)
        time.sleep(TIMEFRAME)

if __name__ == "__main__":
    print("Starting Live Bot...")
    main_loop()
