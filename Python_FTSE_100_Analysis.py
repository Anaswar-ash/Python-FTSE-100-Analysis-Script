import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def analyze_ftse_data():
    """
    Loads FTSE 100 data, performs trend and returns analysis,
    and saves the visualizations as PNG files.
    """
    # --- Load and Prepare Data ---
    try:
        # Load the dataset
        df = pd.read_csv("chart (1).csv")

        # Rename columns for easier access
        df.columns = ['Date', 'FTSE_100']

        # Convert 'Date' column to datetime objects, assuming 'MM/YYYY' format
        df['Date'] = pd.to_datetime(df['Date'], format='%m/%Y')

        # Set Date as the index for time series analysis
        df.set_index('Date', inplace=True)

    except FileNotFoundError:
        print("Error: 'chart (1).csv' not found. Make sure it's in the same directory.")
        return
    except Exception as e:
        print(f"An error occurred during data loading: {e}")
        return

    # --- Analysis & Visualization ---

    # Set a nice style for the plots
    sns.set_theme(style="whitegrid")

    # 1. Historical Trend Plot
    plt.figure(figsize=(12, 7))
    plt.plot(df.index, df['FTSE_100'], label='FTSE 100 Index', color='navy')
    
    # Calculate and plot 12-month rolling mean
    df['rolling_avg_12m'] = df['FTSE_100'].rolling(window=12).mean()
    plt.plot(df.index, df['rolling_avg_12m'], label='12-Month Moving Average', color='red', linestyle='--')
    
    plt.title('FTSE 100 Historical Trend (2000-2025)', fontsize=16)
    plt.xlabel('Date')
    plt.ylabel('FTSE 100 Index Value')
    plt.legend()
    plt.grid(True)
    
    # Save the trend plot
    plt.savefig('ftse_100_historical_trend_python.png')
    print("Saved historical trend plot.")

    # 2. Annual Returns Analysis
    # Resample data to get the last price of each year
    annual_data = df['FTSE_100'].resample('A').last()
    annual_returns = annual_data.pct_change() * 100  # Calculate percentage change

    plt.figure(figsize=(12, 7))
    colors = ['green' if x > 0 else 'red' for x in annual_returns]
    annual_returns.plot(kind='bar', color=colors)
    
    plt.title('FTSE 100 Annual Returns', fontsize=16)
    plt.xlabel('Year')
    plt.ylabel('Annual Return (%)')
    plt.xticks(rotation=45)
    plt.grid(axis='y')

    # Save the annual returns plot
    plt.savefig('ftse_100_annual_returns_python.png')
    print("Saved annual returns plot.")
    
    plt.show() # Optional: displays the plots if running interactively

if __name__ == '__main__':
    analyze_ftse_data()
