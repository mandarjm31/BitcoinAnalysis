import pandas as pd
import matplotlib.pyplot as plt

# Load your full CSV file
df = pd.read_csv('bitcoin_price_timeseries_full.csv')

# Convert timestamp
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df = df.sort_values('Timestamp').reset_index(drop=True)

# Create daily aggregates
df['Date'] = df['Timestamp'].dt.date
daily = df.groupby('Date').agg({
    'Open': 'first',
    'Close': 'last',
    'High': 'max',
    'Low': 'min',
    'Volume': 'sum'
}).reset_index()

# Plot daily candlesticks
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8))

ax1.plot(daily.index, daily['Close'], linewidth=2, color='blue', label='Close')
ax1.fill_between(daily.index, daily['Low'], daily['High'], alpha=0.2)
ax1.set_title('Bitcoin Daily Price Chart', fontsize=14, fontweight='bold')
ax1.set_ylabel('Price (USD)')
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.bar(daily.index, daily['Volume'], color='steelblue', alpha=0.7)
ax2.set_title('Bitcoin Daily Volume', fontsize=14, fontweight='bold')
ax2.set_ylabel('Volume (BTC)')
ax2.set_xlabel('Date')
ax2.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('bitcoin_daily_analysis.png', dpi=300, bbox_inches='tight')
plt.show()