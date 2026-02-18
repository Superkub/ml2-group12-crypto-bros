# indicators.py

import pandas as pd
import numpy as np


class SimpleMovingAverage:

    def __init__(self, window_size: int):
        if window_size <= 0:
            raise ValueError("Error")
        self.window_size = window_size

    def compute(self, data) -> pd.Series:
        if isinstance(data, pd.Series):
            s = data
        else:
            s = pd.Series(data)
        return s.rolling(window=self.window_size).mean()


def add_multiple_smas(df: pd.DataFrame,
                      windows: list,
                      price_column: str = "Price") -> pd.DataFrame:
    
    df = df.copy()
    for w in windows:
        sma = SimpleMovingAverage(w)
        df[f"SMA_{w}"] = sma.compute(df[price_column])
    return df


def generate_signals(df: pd.DataFrame,
                     fast: int = 20,
                     slow: int = 50,
                     price_column: str = "Price") -> pd.DataFrame:
   
    df = df.copy()

  
    fast_col = f"SMA_{fast}"
    slow_col = f"SMA_{slow}"

    if fast_col not in df.columns:
        df[fast_col] = df[price_column].rolling(fast).mean()
    if slow_col not in df.columns:
        df[slow_col] = df[price_column].rolling(slow).mean()

    
    df["Signal"] = 0

    
    df["Signal"] = np.where(
        (df[fast_col] > df[slow_col]) &
        (df[fast_col].shift(1) <= df[slow_col].shift(1)),
        1,
        df["Signal"]
    )

    
    df["Signal"] = np.where(
        (df[fast_col] < df[slow_col]) &
        (df[fast_col].shift(1) >= df[slow_col].shift(1)),
        -1,
        df["Signal"]
    )

    return df


if __name__ == "__main__":
    from dataloader import Dataloader

    dl = Dataloader()
    daily = dl.load_data()
    period = dl.get_random_period(300)

    
    with_smas = add_multiple_smas(period, windows=[20, 50])
    print("With SMA columns:")
    print(with_smas.tail())

    
    signals = generate_signals(with_smas, fast=20, slow=50)
    print("\nSignal distribution:")
    print(signals["Signal"].value_counts())
