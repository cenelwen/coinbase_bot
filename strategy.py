# strategy.py
def generate_signal(df, threshold=0.002):
    """
    Generates Buy/Sell/Hold signals based on predicted vs close prices
    """
    df['signal'] = 0
    df.loc[df['predicted'] > df['close'] * (1 + threshold), 'signal'] = 1
    df.loc[df['predicted'] < df['close'] * (1 - threshold), 'signal'] = -1
    return df
