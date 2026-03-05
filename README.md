# Crypto Bros - Bitcoin Trading Simulator

A menu-driven Bitcoin trading simulator that uses Simple Moving Average (SMA) crossover strategies on historical price data. Built as a school project for educational purposes.

**Disclaimer:** This is NOT a financial or investment advice. All trading is simulated.

## Features

- Load and resample real historical Bitcoin price data (1-minute CSV to daily)
- Calculate SMA 20 and SMA 50 with automatic buy/sell signal generation
- Simulate and compare three trading strategies:
  - **SMA Crossover** (SMA 20 vs SMA 50)
  - **Price vs SMA 50**
  - **Buy & Hold**
- Animated price chart with live signal markers
- Bullish/bearish sentiment analysis with visual bar chart
- Educational explanations of SMA, crossover signals, and market sentiment

## Requirements

- Python 3.8 or higher
- pandas
- matplotlib
- numpy

## Installation

```bash
git clone <repository-url>
cd Crypto.Bot
pip install -r requirements.txt
```

## Data Setup

The program requires a Bitcoin price CSV file. Place it at:

```
data/btcusd_1-min_data.csv
```

The CSV must contain a `Timestamp` column (Unix timestamps in seconds) and a `Close` column.

**Data source:** [Bitcoin Historical Data (Kaggle)](https://www.kaggle.com/datasets/mczielinski/bitcoin-historical-data)
Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Usage

```bash
python main.py
```

Accept the disclaimer, then use the menu:

1. **Load Bitcoin data** - reads and resamples the CSV
2. **Calculate SMA and generate signals** - pick a random period (minimum 50 days)
3. **Show animated chart** - watch price and SMA lines draw in real-time, then see trading results
4. **Show analysis** - bullish/bearish sentiment breakdown with chart
5. **Read explanations** - learn about SMA, signals, and market terms
6. **Exit**

Steps must be done in order: load data first (1), then calculate (2), then options 3-5 become available.

## Project Structure

```
Crypto.Bot/
    main.py              - Entry point, menu controller
    dataloader.py        - CSV loading and daily resampling
    indicators.py        - SMA calculation and signal generation
    analysis.py          - Trading simulation and strategy comparison
    visualization.py     - Animated chart and sentiment visualization
    explanation.py       - Educational text about trading concepts
    requirements.txt     - Python dependencies
    data/
        btcusd_1-min_data.csv  - Bitcoin price data (not included in repo)
```
