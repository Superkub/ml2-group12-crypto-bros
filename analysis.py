# analysis.py

import pandas as pd


class Analyzer:
    def __init__(self, df: pd.DataFrame):               # Stores a copy
        self.df = df.copy()

        has_sma = False                                 #Checking if columns excist.
        for col in self.df.columns:
            if col.startswith("SMA"):
                has_sma = True
                break

        if not has_sma:
            print("No SMA columns found")

    def get_signals(self):
        if "Signal" not in self.df.columns:
            print("No Signal column found!")
            return pd.DataFrame()

        signals = self.df[self.df["Signal"] != 0].copy()
        return signals

    def _get_hold_start_price(self):
        sma_columns = [col for col in self.df.columns if col.startswith("SMA_")]
        valid_rows = self.df.dropna(subset=sma_columns)

        if len(valid_rows) > 0:
            return valid_rows["Price"].iloc[0]
        else:
            return self.df["Price"].iloc[0]

    def simulate_trading(self, start_capital: float = 1000.0):
        if "Signal" not in self.df.columns:
            print("No Signal column found!")
            return None

        prices = self.df["Price"]
        cash = start_capital
        btc = 0.0
        holding = False
        trades = []

        for i in range(len(self.df)):
            signal = self.df["Signal"].iloc[i]
            price = prices.iloc[i]
            date = self.df.index[i]

            if signal == 1 and not holding:
                btc = cash / price
                trades.append({"date": date, "type": "BUY",
                               "price": round(price, 2), "btc": round(btc, 6),
                               "value": round(cash, 2)})
                cash = 0.0
                holding = True

            elif signal == -1 and holding:
                cash = btc * price
                trades.append({"date": date, "type": "SELL",
                               "price": round(price, 2), "btc": round(btc, 6),
                               "value": round(cash, 2)})
                btc = 0.0
                holding = False

        last_price = prices.iloc[-1]
        if holding:
            final = btc * last_price
        else:
            final = cash

        profit = final - start_capital

        return {
            "final": round(final, 2),
            "profit": round(profit, 2),
            "percent": round((profit / start_capital) * 100, 2),
            "trades": trades,
            "num_trades": len(trades),
        }

    def simulate_sma50_only(self, start_capital: float = 1000.0):
        if "SMA_50" not in self.df.columns:
            print("No SMA_50 column found!")
            return None

        prices = self.df["Price"]
        sma50 = self.df["SMA_50"]
        cash = start_capital
        btc = 0.0
        holding = False
        trades = []

        for i in range(1, len(self.df)):
            price = prices.iloc[i]
            prev_price = prices.iloc[i - 1]
            sma_val = sma50.iloc[i]
            prev_sma = sma50.iloc[i - 1]
            date = self.df.index[i]

            
            if pd.isna(sma_val) or pd.isna(prev_sma):                                # Skip if SMA not ready yet (NaN)
                continue
                                                                                   
            if price > sma_val and prev_price <= prev_sma and not holding:          # BUY: price crosses above SMA 50
                btc = cash / price
                trades.append({"date": date, "type": "BUY",
                               "price": round(price, 2), "btc": round(btc, 6),
                               "value": round(cash, 2)})
                cash = 0.0
                holding = True

            elif price < sma_val and prev_price >= prev_sma and holding:             # SELL: price crosses below SMA 50       
                cash = btc * price
                trades.append({"date": date, "type": "SELL",
                               "price": round(price, 2), "btc": round(btc, 6),
                               "value": round(cash, 2)})
                btc = 0.0
                holding = False

        last_price = prices.iloc[-1]
        if holding:
            final = btc * last_price
        else:
            final = cash

        profit = final - start_capital

        return {
            "final": round(final, 2),
            "profit": round(profit, 2),
            "percent": round((profit / start_capital) * 100, 2),
            "trades": trades,
            "num_trades": len(trades),
        }

    def print_trading_results(self, start_capital: float = 1000.0):
        crossover = self.simulate_trading(start_capital)
        sma50 = self.simulate_sma50_only(start_capital)

        if crossover is None:
            return None

        
        prices = self.df["Price"]                                               # Buy & hold
        last_price = prices.iloc[-1]
        hold_start_price = self._get_hold_start_price()
        hold_btc = start_capital / hold_start_price
        hold_final = round(hold_btc * last_price, 2)
        hold_profit = round(hold_final - start_capital, 2)
        hold_percent = round((hold_profit / start_capital) * 100, 2)

        print(f"\n{'='*55}")
        print(f"  TRADING SIMULATION RESULTS")
        print(f"{'='*55}")
        print(f"  Start capital:     ${start_capital:.2f}")
        print(f"  Period:            {self.df.index[0].date()} to {self.df.index[-1].date()}")
        print(f"  Start price:       ${hold_start_price:.2f}")
        print(f"  End price:         ${last_price:.2f}")
        print(f"{'='*55}")

        print(f"\n  1) SMA CROSSOVER (SMA 20 vs SMA 50):")                                              #SMA Crossover
        print(f"     Final value:    ${crossover['final']:.2f}")
        if crossover['profit'] >= 0:
            print(f"     Profit:         +${crossover['profit']:.2f} (+{crossover['percent']}%)")
        else:
            print(f"     Loss:           -${abs(crossover['profit']):.2f} ({crossover['percent']}%)")
        print(f"     Trades made:    {crossover['num_trades']}")

        if sma50 is not None:
            print(f"\n  2) PRICE vs SMA 50:")
            print(f"     Final value:    ${sma50['final']:.2f}")
            if sma50['profit'] >= 0:
                print(f"     Profit:         +${sma50['profit']:.2f} (+{sma50['percent']}%)")
            else:
                print(f"     Loss:           -${abs(sma50['profit']):.2f} ({sma50['percent']}%)")
            print(f"     Trades made:    {sma50['num_trades']}")

        print(f"\n  3) BUY & HOLD:")
        print(f"     Final value:    ${hold_final:.2f}")
        if hold_profit >= 0:
            print(f"     Profit:         +${hold_profit:.2f} (+{hold_percent}%)")
        else:
            print(f"     Loss:           -${abs(hold_profit):.2f} ({hold_percent}%)")

        strategies = {"SMA Crossover": crossover['final'],
                      "Price vs SMA 50": sma50['final'] if sma50 else 0,
                      "Buy & Hold": hold_final}
        winner = max(strategies, key=strategies.get)

        print(f"\n  WINNER: {winner}!")
        print(f"{'='*55}")

        if crossover['trades']:
            print(f"\n  CROSSOVER TRADE LOG:")
            for t in crossover['trades']:
                if t['type'] == 'BUY':
                    print(f"    {t['date'].date()} | BUY  at ${t['price']:.2f} | Got {t['btc']:.6f} BTC")
                else:
                    print(f"    {t['date'].date()} | SELL at ${t['price']:.2f} | Got ${t['value']:.2f}")

        if sma50 is not None and sma50['trades']:
            print(f"\n  SMA 50 TRADE LOG:")
            for t in sma50['trades']:
                if t['type'] == 'BUY':
                    print(f"    {t['date'].date()} | BUY  at ${t['price']:.2f} | Got {t['btc']:.6f} BTC")
                else:
                    print(f"    {t['date'].date()} | SELL at ${t['price']:.2f} | Got ${t['value']:.2f}")

        return crossover, sma50

    def get_summary(self, fast: int, slow: int):
        fast_col = f"SMA_{fast}"
        slow_col = f"SMA_{slow}"

        if fast_col not in self.df.columns or slow_col not in self.df.columns:
            print(f"Could not find columns {fast_col} and/or {slow_col}")
            return

        valid = self.df.dropna(subset=[fast_col, slow_col])                      # Use the full period, but only rows where SMA values exist
        total = len(valid)

        if total == 0:
            print("Not enough data to calculate bullish/bearish.")
            return

        bullish_days = int((valid[fast_col] > valid[slow_col]).sum())
        bearish_days = int((valid[fast_col] < valid[slow_col]).sum())
        bull_pct = round((bullish_days / total) * 100, 1)
        bear_pct = round((bearish_days / total) * 100, 1)


        signals = self.get_signals()
        buy_count = len(signals[signals["Signal"] == 1])
        sell_count = len(signals[signals["Signal"] == -1])

        
        last_fast = valid[fast_col].iloc[-1]                        # Current trend
        last_slow = valid[slow_col].iloc[-1]
        if last_fast > last_slow:
            current = "BULLISH (SMA 20 is above SMA 50)"
        else:
            current = "BEARISH (SMA 20 is below SMA 50)"

        print(f"\n{'='*55}")
        print(f"  MARKET SENTIMENT ANALYSIS")
        print(f"{'='*55}")
        print(f"  Period: {valid.index[0].date()} to {valid.index[-1].date()}")
        print(f"  Method: SMA {fast} vs SMA {slow}")
        print(f"  When SMA {fast} > SMA {slow} = Bullish (uptrend)")
        print(f"  When SMA {fast} < SMA {slow} = Bearish (downtrend)")
        print(f"{'='*55}")
        print(f"\n  {total} days analyzed:")
        print(f"  Bullish days: {bullish_days}/{total} ({bull_pct}%)")
        print(f"  Bearish days: {bearish_days}/{total} ({bear_pct}%)")
        print(f"\n  Current trend: {current}")
        print(f"\n  Total BUY signals:  {buy_count}")
        print(f"  Total SELL signals: {sell_count}")
        print(f"{'='*55}")

    def get_dataframe(self):
        return self.df


if __name__ == "__main__":
    from dataloader import Dataloader
    from indicators import add_multiple_smas, generate_signals

    dl = Dataloader()
    dl.load_data()
    period = dl.get_random_period(300)

    df = add_multiple_smas(period, windows=[20, 50])
    df = generate_signals(df, fast=20, slow=50)

    analyzer = Analyzer(df)
    analyzer.print_trading_results(start_capital=1000.0)
