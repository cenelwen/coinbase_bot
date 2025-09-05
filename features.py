# features.py
import pandas as pd

def add_ma_features(df, short_window=10, long_window=30):
    """
    Add moving averages and crossover signals.
    """
    df["MA_short"] = df["close"].rolling(window=short_window).mean()
    df["MA_long"] = df["close"].rolling(window=long_window).mean()

    df["signal"] =
