# backtest.py
import pandas as pd

def backtest(df, account_balance=1000.0, risk_per_trade=0.02, stop_loss_pct=0.02, take_profit_pct=0.05):
    """
    Simulates trades on historical data using signals from df['signal']
    Returns equity curve and trade log
    """
    balance = account_balance
    trade_log = []
    equity_curve = []

    for i in range(1, len(df)):
        signal = df['signal'].iloc[i]
        price = df['close'].iloc[i]

        if signal == 0:
            equity_curve.append(balance)
            continue

        # Calculate position size
        position_size = balance * risk_per_trade / stop_loss_pct
        position_value = min(position_size, balance)

        # Simulate trade outcome
        if signal == 1:  # BUY
            stop_loss = price * (1 - stop_loss_pct)
            take_profit = price * (1 + take_profit_pct)
            exit_price = take_profit if df['high'].iloc[i] >= take_profit else (stop_loss if df['low'].iloc[i] <= stop_loss else price)
            pnl = (exit_price - price) / price * position_value
        elif signal == -1:  # SELL
            stop_loss = price * (1 + stop_loss_pct)
            take_profit = price * (1 - take_profit_pct)
            exit_price = take_profit if df['low'].iloc[i] <= take_profit else (stop_loss if df['high'].iloc[i] >= stop_loss else price)
            pnl = (price - exit_price) / price * position_value

        balance += pnl
        trade_log.append({
            'time': df['time'].iloc[i],
            'signal': signal,
            'entry_price': price,
            'exit_price': exit_price,
            'pnl': pnl,
            'balance': balance
        })
        equity_curve.append(balance)

    return pd.DataFrame(trade_log), equity_curve
