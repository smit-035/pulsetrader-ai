import numpy as np

def create_features(df):
    df = df.copy()

    # Ensure numeric
    df["Close"] = df["Close"].astype(float)

    # Calculate returns safely
    df["return"] = df["Close"].pct_change()

    # Moving average
    df["ma_3"] = df["Close"].rolling(3).mean()

    # Target
    df["target"] = (df["Close"].shift(-1) > df["Close"]).astype(int)

    # Replace inf / -inf with NaN
    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Drop rows with NaN
    df.dropna(inplace=True)

    FEATURES = ["return", "ma_3"]
    return df, FEATURES
