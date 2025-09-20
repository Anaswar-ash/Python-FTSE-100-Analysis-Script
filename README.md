# Python-FTSE-100-Analysis-Script
Python FTSE 100 Analysis 2000-2025
FTSE 100 Historical Trend Analysis (Python)
📈 Project Overview
This project analyzes the historical performance of the FTSE 100 index from 2000 to 2025 using a Python script. The analysis visualizes the long-term trend of the index and also calculates and displays the annual returns to provide a deeper insight into its year-over-year performance.

Author: Ash

💾 Data
The dataset used for this analysis is chart (1).csv, which contains monthly data for the FTSE 100 index. The data spans from the year 2000 to 2025.

Data Source: curvo.eu

🛠️ Tools and Libraries
Python: The programming language used for the analysis.

Pandas: For data loading, manipulation, and time-series analysis.

Matplotlib & Seaborn: For creating high-quality data visualizations.

🚀 How to Run the Project
Prerequisites: Make sure you have Python (3.6 or newer) and pip installed.

Set up a Virtual Environment (Recommended):

# Create a virtual environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\activate

# Activate it (macOS/Linux)
source venv/bin/activate

Install Dependencies: Install the required packages using the requirements.txt file.

pip install -r requirements.txt

Run the analysis script: Execute the Python script from your terminal.

python analysis.py

The script will generate two plots:

ftse_100_historical_trend_python.png: Shows the overall trend.

ftse_100_annual_returns_python.png: A bar chart of annual returns.

📊 Results and Visualizations
FTSE 100 Historical Trend
This plot shows the fluctuation of the FTSE 100 index over the years. The dotted red line represents the 12-month moving average, which helps to visualize the underlying trend more clearly.

(Insert your ftse_100_historical_trend_python.png image here after you run the script)

FTSE 100 Annual Returns
This bar chart provides a clear view of the market's performance each year, showing which years were positive (green) and which were negative (red).

(Insert your ftse_100_annual_returns_python.png image here after you run the script)