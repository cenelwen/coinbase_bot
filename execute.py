# execute.py
from coinbase_advanced_trader.enhanced_rest_client import EnhancedRESTClient
from config import API_KEY, API_SECRET

client = EnhancedRESTClient(api_key=API_KEY, api_secret=API_SECRET)

def execute_trade(signal, account_balance, stop_loss_pct, take_profit_pct, ticker):
    """
    Executes a trade based on signal (1=buy, -1=sell, 0=hold)
    """
    if signal == 0:
        return None

    funds = round(account_balance * 0.01, 2)  # example: 1% of account balance

    if signal == 1:
        order = client.place_order(
            product_id=ticker,
            side='buy',
            order_type='market',
            funds=funds
        )
    else:
        order = client.place_order(
            product_id=ticker,
            side='sell',
            order_type='market',
            funds=funds
        )

    executed_price = float(order.get('filled_avg_price', 0))
    return executed_price
