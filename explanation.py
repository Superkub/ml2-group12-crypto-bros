#explanation.py

class Explanation:

    @staticmethod
    def sma_info():
        print("""
Simple Moving Average (SMA)

SMA(20) = average of the last 20 closing prices (short SMA)  
SMA(50) = average of the last 50 closing prices (long SMA)

Golden Cross: SMA(20) crosses above SMA(50) → typically bullish  
Death Cross: SMA(20) crosses below SMA(50) → typically bearish
""")


    @staticmethod
    def signal_info():
        print("""
Crossover Signals

Buy: SMA(20) crosses above SMA(50)  
Sell: SMA(20) crosses below SMA(50)

Lagging indicators. Work best in strong trends.  
Frequent false signals in sideways markets.

Not financial advice.
""")


    @staticmethod
    def bullish_bearish_info():
        print("""
Bullish = Positive trend – expecting the price to go UP (bull points horns upward).  
Bearish = Negative trend – expecting the price to go DOWN (bear points downward)
""")
if __name__ == "__main__":
    exp = Explanation()
    exp.sma_info()
    exp.signal_info()
    exp.bullish_bearish_info()