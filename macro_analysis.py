import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. NUMPY: Generate synthetic multi-variable data
np.random.seed(42)
days = np.arange(1, 101)

# Simulate a Geopolitical Risk Index (0 to 100) with a sudden spike at Day 60
risk_index = np.random.normal(loc=40, scale=5, size=100)
risk_index[59:65] += 35  # Simulating a sudden crisis/shockpoint

# Simulate Commodity Price (closely tracking the risk index with some noise)
commodity_price = 80 + (risk_index * 0.5) + np.random.normal(0, 2, size=100)


# 2. PANDAS: Structure and clean the data into a DataFrame
data = {
    'Day': days,
    'Geopolitical_Risk': risk_index,
    'Commodity_Price_USD': commodity_price
}
df = pd.DataFrame(data)

# Calculate a 7-day rolling average using Pandas to smooth out daily noise
df['Price_7Day_MA'] = df['Commodity_Price_USD'].rolling(window=7, min_periods=1).mean()


# 3. MATPLOTLIB: Design a publication-grade visualization
plt.figure(figsize=(10, 6))

# Plot the raw price and the smoothed rolling average
plt.plot(df['Day'], df['Commodity_Price_USD'], color='gray', alpha=0.4, linestyle='--', label='Daily Spot Price')
plt.plot(df['Day'], df['Price_7Day_MA'], color='darkred', linewidth=2.5, label='7-Day Rolling Trend')

# Highlight and annotate the market shockpoint (around Day 60)
plt.axvspan(60, 65, color='orange', alpha=0.2, label='Geopolitical Shock Window')
plt.annotate('Risk Index Spike (+35%)', 
             xy=(60, df['Price_7Day_MA'].iloc[60]), 
             xytext=(35, 115),
             arrowprops=dict(facecolor='black', arrowstyle='->', lw=1.2))

# Customize layout anatomy
plt.title('Impact of Geopolitical Risk Shocks on Commodity Pricing Trajectories', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Timeline (Days)', fontsize=11)
plt.ylabel('Price per Unit (USD)', fontsize=11)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper left')

# Tighten layout and display
plt.tight_layout()
plt.show()
