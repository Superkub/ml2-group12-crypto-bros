# dataloader.py

import pandas as pd
import random


class Dataloader:
    
    def __init__(self, csvfile: str = "data/btcusd_1-min_data.csv"):
        self.csvfile = csvfile
        self.daily_data = None

    def load_data(self):
        df = pd.read_csv(self.csvfile)


        require = {"Timestamp", "Close"}
        missing = require - set(df.columns)
        if missing:
            raise ValueError(f"Missing columns: {missing}")

        df["Date"] = pd.to_datetime(df["Timestamp"], unit="s")
        df.set_index("Date", inplace=True)
        df.sort_index(inplace=True)

        
        daily = df["Close"].resample("D").last().dropna().to_frame(name="Price")
        daily.index.name = None

        self.daily_data = daily
        return self.daily_data

    def get_date_range(self):
        if self.daily_data is None:
            return None, None
        return self.daily_data.index.min(), self.daily_data.index.max()

    def get_random_period(self, days: int):
        if self.daily_data is None:
            raise ValueError("You must call load_data() first!")
        if days <= 0:
            raise ValueError("Number of days must be greater than 0")

        total_days = len(self.daily_data)
        if total_days < days:
            raise ValueError(f"Not enough data: have {total_days} days, need {days}")

        start = random.randint(0, total_days - days)
        return self.daily_data.iloc[start:start + days]


if __name__ == "__main__":
    dl = Dataloader()
    daily = dl.load_data()

    print("First rows:")
    print(daily.head())
    print(f"\nDate range: {dl.get_date_range()}")
    print(f"\nRandom 10-day period:")
    print(dl.get_random_period(10))
