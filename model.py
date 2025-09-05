# model.py
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
import numpy as np

def train_model(df, features):
    """
    Train a RandomForest model to predict next closing price.
    Computes RMSE for evaluation.
    """
    # Target is next closing price
    df['target'] = df['close'].shift(-1)
    df.dropna(inplace=True)

    # Features and target
    X = df[features]
    y = df['target']

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

    # Train model
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X_train, y_train)

    # Predictions
    y_pred = model.predict(X_test)

    # RMSE calculation compatible with all sklearn versions
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    print("RMSE:", rmse)

    return model

def predict(model, df, features):
    """
    Make predictions for the given DataFrame.
    """
    df['predicted'] = model.predict(df[features])
    return df['predicted']
