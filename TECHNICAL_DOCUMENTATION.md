Technical Documentation - Crypto Bros Bitcoin Trading Simulator

1. Project Overview

Crypto Bros is a Bitcoin trading simulator. Uses random generated btc.data for learning purposes only.

2. Data Flow Diagram

The program is split into separate files that each do one job. Data starts at the Dataloader, gets processed through the Indicators and Analyzer, and ends up visualized on screen. main.py ties it all together with a menu i terminal.


┌─────────────┐      ┌──────────────┐     ┌──────────────┐     ┌────────────────┐
│  Dataloader │────> │  Indicators  │────>│   Analyzer   │────>│ Visualization  │
│             │      │              │     │              │     │                │
│ Reads CSV,  │      │ Adds SMA_20, │     │ Simulates 3  │     │ Animated chart,│
│ resamples to│      │ SMA_50 cols, │     │ strategies,  │     │ sentiment plot │
│ daily prices│      │ generates    │     │ calculates   │     │                │
│             │      │ Signal col   │     │ profit/loss  │     │                │
└─────────────┘      └──────────────┘     └──────────────┘     └────────────────┘
       │                    │                    │                      │
       └────────────────────┴────────────────────┴──────────────────────┘
                                     │
                              ┌──────┴──────┐
                              │   main.py   │
                              │             │
                              │ Menu-driven │
                              │ controller  │
                              └─────────────┘
                                     │
                              ┌──────┴──────┐
                              │ Explanation │
                              │             │
                              │ Educational │
                              │ text output │
                              └─────────────┘




| Stage |    Input    |     Output     |
|-------|-------------|----------------|
| Dataloader    | Raw CSV with 1-minute BTC/USD prices | Table of daily prices, indexed by date |
| Indicators    | Daily price table                    | Same table with SMA 20, SMA 50, and Signal columns added |
| Analyzer      | Table with SMAs and signals          | Trading results: final value, profit, trade logs |
| Visualization | Table with SMAs and signals          | Charts on screen (animated price chart, sentiment bars) |


 3. Component Descriptions

3.1 dataloader.py

The Dataloader reads a CSV file with Bitcoin prices recorded every minute. We don't need that much detail, so it resamples everything to daily prices by grabbing the last closing price of each day.

       It also has a get_random_period method that picks a random window of X days from the data. That way each time you run the program you get a different time period to test on.

              The output is a pandas DataFrame with dates as the index and a Price column.

3.2 indicators.py

This is where the math happens. There's a SimpleMovingAverage class that does rolling averages, and two functions on top of it:

       add_multiple_smas adds SMA columns to the data. We use a 20-day and 50-day window. The 20-day SMA reacts quickly to price changes, the 50-day one smooths things out more and shows longer trends.

       generate_signals finds crossover points between the two SMAs. When SMA 20 crosses above SMA 50, that's a buy signal (1). When it crosses below, that's a sell signal (-1). It checks this by comparing today's values to yesterday's using NumPy.

              No output, indicator SMA available for analysis.
analysis.py

The Analyzer takes the data  and simulates three trading strategies to compare them:

       1. SMA Crossover: follows the crossover signals. Buys when SMA 20 crosses above SMA 50, sells when it crosses below.
       2. Price vs SMA 50: a simpler approach. Buys when the actual price goes above the 50-day average, sells when it drops below.
       3. Buy & Hold: just buys Bitcoin on day one and sits on it. No trading at all. This is the baseline to see if active trading was even worth it.

              The two simulation methods both work the same way: start with $1000 cash, go through each day, buy when the signal says buy, sell when it says sell. On a buy, all cash converts to BTC. On a sell, all BTC converts back to cash. At the end, whatever you're holding gets valued and that's your final number.

              print_trading_results runs all three, prints out who won, and shows the trade logs with dates and prices.

              There's also bullish_bearish_percent that checks how many recent days were bullish (SMA 20 above SMA 50) vs bearish, and get_summary that prints the full sentiment breakdown.

3.4 visualization.py

All the chart stuff lives here. Three methods:

       plot_animated() draws the price and SMA lines gradually, day by day, as an animation. Buy signals pop up as green up-arrows, sell signals as red down-arrows. It skips the warmup period before the SMAs have enough data.

       plot_static() shows the full chart at once without animation. Good for quick testing.

       plot_sentiment() makes two charts stacked vertically. The top one shows price with SMA lines and green/red shading for bullish and bearish zones. The bottom one is a simple bar chart with the bullish vs bearish percentages.

3.5 explanation.py

Three methods that print text explaining what SMA is, how crossover signals work (golden cross / death cross), and what bullish and bearish mean. Just educational text, no actual logic.

3.6 main.py

The entry point. Shows a disclaimer, then gives you a menu:

       1. Load Bitcoin data from CSV
       2. Pick a random time period and calculate SMAs + signals
       3. Watch the animated chart, then see trading results
       4. See bullish/bearish sentiment with a chart
       5. Read explanations of the concepts
       6. Exit

              Steps have to be done in order: load data first, then calculate, then you unlock the chart and analysis options.


4. How to Run the Program

Requirements:

Python
pandas
matplotlib
numpy

Installation:
pip install -r requirements.txt


Data Setup:
Put the Bitcoin CSV file here:
data/btcusd_1-min_data.csv

It needs a Timestamp column (Unix timestamps in seconds) and a Close column.

Running
python main.py


Type "yes" to accept the disclaimer, CSV will then auto load and resampled in the Dataloader. Press 1 to Calculate SMA and generate signals (minimum 50 days because of SMA 50). Options 2-3 will then be available to use in the main menu.

Running Files Individually

You can test each file on its own:

python dataloader.py       -- tests data loading
python indicators.py       -- tests SMA calculation
python analysis.py         -- tests trading simulation
python visualization.py    -- tests the static chart
python explanation.py      -- prints all explanations



5. Project Structure
CryptoBros
├── main.py              # Entry point, menu controller
├── dataloader.py        # CSV loading and daily resampling
├── indicators.py        # SMA calculation and signal generation
├── analysis.py          # Trading simulation and strategy comparison
├── visualization.py     # Animated and static chart rendering
├── explanation.py       # Educational text about trading concepts
├── requirements.txt     # Python package dependencies
├── disclaimer.txt       # Disclaimer text
├── data/
│   └── btcusd_1-min_data.csv   # Bitcoin price data
└── README.md
