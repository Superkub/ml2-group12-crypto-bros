# visualization.py


import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


class Visualization:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def plot_animated(self, sma_periods: list, speed: int = 3,
                      interval_ms: int = 50,
                      title: str = "Bitcoin Price with SMA (Animated)"):
        sma_cols = [f"SMA_{p}" for p in sma_periods if f"SMA_{p}" in self.df.columns]
        plot_df = self.df.dropna(subset=sma_cols)

        if len(plot_df) == 0:
            print("Not enough data to animate.")
            return None

        fig, ax = plt.subplots(figsize=(12, 6))

        
        dates = plot_df.index
        prices = plot_df["Price"].values

        
        price_line, = ax.plot([], [], label="Price", color="blue", linewidth=1.2)

        
        colors = ["orange", "green", "red", "purple"]
        sma_lines = {}
        sma_data = {}

        for i, period in enumerate(sma_periods):
            col = f"SMA_{period}"
            if col in plot_df.columns:
                color = colors[i % len(colors)]
                line, = ax.plot([], [], label=f"SMA {period}",
                                color=color, linewidth=1.5)
                sma_lines[period] = line
                sma_data[period] = plot_df[col].values

        
        ax.set_xlim(dates[0], dates[-1])
        ax.set_ylim(prices.min() * 0.95, prices.max() * 1.05)
        ax.set_title(title)
        ax.set_xlabel("Date")
        ax.set_ylabel("Price (USD)")
        ax.legend(loc="upper left")
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=25)

        
        signal_drawn_up_to = [0]

        def init():
            price_line.set_data([], [])
            for line in sma_lines.values():
                line.set_data([], [])
            return [price_line] + list(sma_lines.values())

        def update(frame):
            x = dates[:frame]
            y = prices[:frame]
            price_line.set_data(x, y)

            for period, line in sma_lines.items():
                sma_y = sma_data[period][:frame]
                line.set_data(x, sma_y)

            
            if "Signal" in plot_df.columns:
                new_data = plot_df.iloc[signal_drawn_up_to[0]:frame]
                buys = new_data[new_data["Signal"] == 1]
                sells = new_data[new_data["Signal"] == -1]

                if len(buys) > 0:
                    ax.scatter(buys.index, buys["Price"],
                               marker="^", color="green", s=100, zorder=5)
                if len(sells) > 0:
                    ax.scatter(sells.index, sells["Price"],
                               marker="v", color="red", s=100, zorder=5)

                signal_drawn_up_to[0] = frame

            return [price_line] + list(sma_lines.values())

        
        total_frames = len(plot_df)
        frames = range(1, total_frames + 1, speed)

        
        ani = FuncAnimation(
            fig,
            update,
            init_func=init,
            frames=frames,
            interval=interval_ms,
            repeat=False,
            blit=False
        )

        plt.tight_layout()
        plt.show()
        return ani

    def plot_sentiment(self, fast: int = 20, slow: int = 50):
        fast_col = f"SMA_{fast}"
        slow_col = f"SMA_{slow}"

       
        valid = self.df.dropna(subset=[fast_col, slow_col])

        if len(valid) == 0:
            print("Not enough data to show sentiment.")
            return

        
        bullish_days = int((valid[fast_col] > valid[slow_col]).sum())
        bearish_days = int((valid[fast_col] < valid[slow_col]).sum())
        total = len(valid)
        bull_pct = round((bullish_days / total) * 100, 1)
        bear_pct = round((bearish_days / total) * 100, 1)

       
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8),
                                        gridspec_kw={"height_ratios": [3, 1]})

        
        ax1.plot(valid.index, valid["Price"], label="Price", color="blue", linewidth=1.2)
        ax1.plot(valid.index, valid[fast_col], label=f"SMA {fast}",
                 color="orange", linewidth=1.5)
        ax1.plot(valid.index, valid[slow_col], label=f"SMA {slow}",
                 color="green", linewidth=1.5)

        
        ax1.fill_between(valid.index, valid["Price"].min() * 0.95,
                         valid["Price"].max() * 1.05,
                         where=valid[fast_col] > valid[slow_col],
                         color="green", alpha=0.1, label="Bullish zone")
        ax1.fill_between(valid.index, valid["Price"].min() * 0.95,
                         valid["Price"].max() * 1.05,
                         where=valid[fast_col] < valid[slow_col],
                         color="red", alpha=0.1, label="Bearish zone")

        ax1.set_title(f"Bullish/Bearish Sentiment (SMA {fast} vs SMA {slow})")
        ax1.set_ylabel("Price (USD)")
        ax1.legend(loc="upper left")
        ax1.grid(True, alpha=0.3)
        plt.setp(ax1.get_xticklabels(), rotation=25)

        
        bars = ax2.bar(["Bullish", "Bearish"], [bull_pct, bear_pct],
                       color=["green", "red"])
        ax2.set_ylim(0, 100)
        ax2.set_ylabel("Percent (%)")
        ax2.set_title(f"{total} days analyzed: {bullish_days} bullish, {bearish_days} bearish")

       
        for bar, pct in zip(bars, [bull_pct, bear_pct]):
            ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2,
                     f"{pct}%", ha="center", fontsize=14, fontweight="bold")

        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    from dataloader import Dataloader
    from indicators import add_multiple_smas, generate_signals

    dl = Dataloader()
    dl.load_data()
    period = dl.get_random_period(300)

    df = add_multiple_smas(period, windows=[20, 50])
    df = generate_signals(df, fast=20, slow=50)

    viz = Visualization(df)
    viz.plot_animated(sma_periods=[20, 50])
