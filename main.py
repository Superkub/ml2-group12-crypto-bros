# main.py

from dataloader import Dataloader
from indicators import add_multiple_smas, generate_signals
from analysis import Analyzer
from visualization import Visualization
from explanation import Explanation


def show_disclaimer():
   
    print("""
============================================================
              DISCLAIMER - PLEASE READ
============================================================

  This program was created as a school project.
  It is NOT financial or investment advice.
  The authors are not responsible for any financial decisions
  or losses resulting from the use of this software.

  All trading signals are simulated for educational purposes.

============================================================
    """)

    while True:
        answer = input("Do you accept? (yes/no): ").strip().lower()
        if answer == "yes":
            return True
        elif answer == "no":
            print("You declined. Exiting program. Goodbye!")
            return False
        else:
            print("Please type 'yes' or 'no'.")

    


def main():
    # Show disclaimer first - exit if user says no
    accepted = show_disclaimer()
    if not accepted:
        return

    print("\n=== CRYPTO BROS - Bitcoin Trading Simulator ===")
    print("    Start capital: $1,000.00\n")

    # Set up variables
    dl = Dataloader()
    data_loaded = False
    df = None
    analyzer = None

    # SMA settings
    fast_sma = 20
    slow_sma = 50
    sma_periods = [fast_sma, slow_sma]
    
    try:
        dl.load_data()
        start, end = dl.get_date_range()
        print(f"Data loaded! Period: {start.date()} to {end.date()}")
        print(f"Total {len(dl.daily_data)} days of data.")
        data_loaded = True
    except FileNotFoundError:
        print("Error: CSV file not found!")
        print("Make sure 'data/btcusd_1-min_data.csv' exists.")
    except Exception as e:
        print(f"Error loading data: {e}")
    

    while True:
        print("\n--- Menu ---")
        print("1. Calculate SMA and generate signals ")
        print("2. Show animated chart")
        print("3. Show analysis (bullish/bearish")
        print("4. Read explanations (SMA, signals))")
        print("5. Exit")
    

        choice = input("\nChoose (1-5): ").strip()

        # ---- 1: Load data ----
      

        # ---- 2: Calculate SMA + signals ----
        if choice == "1":
            if not data_loaded:
                print("You must load data first! (option 1)")
                continue

            try:
                days = input("Minimum 50 days because of SMA 50:").strip()
                days = int(days)

                period = dl.get_random_period(days)
                print(f"Retrieved random period of {days} days.")

                # Add SMAs (both 20 and 50)
                df = add_multiple_smas(period, windows=sma_periods)
                print(f"SMA_{fast_sma} and SMA_{slow_sma} calculated.")

                # Generate crossover signals (SMA 20 vs SMA 50)
                df = generate_signals(df, fast=fast_sma, slow=slow_sma)
                print("Buy/sell signals generated.")

                # Create analyzer
                analyzer = Analyzer(df)
                print("\nDone! You can now use options 3-4.")

            except ValueError as e:
                print(f"Error: {e}")

        # ---- 3: Animated chart ----
        elif choice == "2":
            if df is None:
                print("You must calculate SMA first! (option 2)")
                continue

            print("Starting animation... (close the window to continue)")
            viz = Visualization(df)
            viz.plot_animated(sma_periods=sma_periods, speed=3, interval_ms=50)

            # After animation, show all three trading results
            print("\nAnimation finished! Here are your trading results:")
            analyzer.print_trading_results(start_capital=1000.0)

        # ---- 4: Show analysis ----
        elif choice == "3":
            if analyzer is None or df is None:
                print("You must calculate SMA first! (option 2)")
                continue
            analyzer.get_summary(fast=fast_sma, slow=slow_sma)
            viz = Visualization(df)
            viz.plot_sentiment(fast=fast_sma, slow=slow_sma)

        # ---- 5: Explanations ----
        elif choice == "4":
            exp = Explanation()
            print("\nWhat would you like to read about?")
            print("a. What is SMA?")
            print("b. What do the signals mean?")
            print("c. What is bullish/bearish?")
            sub = input("Choose (a/b/c): ").strip().lower()

            if sub == "a":
                exp.sma_info()
            elif sub == "b":
                exp.signal_info()
            elif sub == "c":
                exp.bullish_bearish_info()
            else:
                print("Invalid choice.")

        # ---- 6: Exit ----
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
