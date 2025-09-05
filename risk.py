# risk.py

from config import MAX_RISK_PER_TRADE

def calculate_position_size(account_balance, stop_loss_pct):
    """
    Calculates position size based on max risk per trade and stop-loss percentage.
    account_balance: total account in USD
    stop_loss_pct: stop-loss distance in decimal (e.g., 0.02 = 2%)
    """
    if stop_loss_pct <= 0:
        stop_loss_pct = 0.01  # minimum 1% to prevent division by zero
    return account_balance * MAX_RISK_PER_TRADE / stop_loss_pct
