import pandas as pd 
import json
import matplotlib.pyplot as plt
import mplfinance as mpf

f = open('data_daily.json')
data = json.load(f)
df = pd.DataFrame.from_dict(data["Time Series (Digital Currency Daily)"], orient='index')
print(df.shape)
print(df.columns)

# Rename columns to match the expected format for mplfinance
df.columns = ['Open', 'High', 'Low', 'Close', 'Volume']

print(df.shape)
print(df.columns)

# Convert columns to numeric
df = df.apply(pd.to_numeric, errors='coerce')

# Plot the time series data
plt.figure(figsize=(10, 6))
plt.plot(df.index, df['Close'], label='Close Price')
plt.xlabel('Date')
plt.ylabel('Price')
plt.title('Time Series Data - Close Price')
plt.legend()
plt.show()

# Plot candlestick chart
df.index = pd.to_datetime(df.index)
mpf.plot(df, type='candle', style='charles', title='Candlestick Chart', ylabel='Price')

# Plot line plot for OHLC and volume data
fig, ax1 = plt.subplots(figsize=(10, 6))

ax1.set_xlabel('Date')
ax1.set_ylabel('Price')
ax1.plot(df.index, df['Open'], label='Open', color='blue')
ax1.plot(df.index, df['High'], label='High', color='green')
ax1.plot(df.index, df['Low'], label='Low', color='red')
ax1.plot(df.index, df['Close'], label='Close', color='black')
ax1.legend(loc='upper left')

ax2 = ax1.twinx()
ax2.set_ylabel('Volume')
ax2.plot(df.index, df['Volume'], label='Volume', color='purple')
ax2.legend(loc='upper right')

plt.title('OHLC and Volume Data')
plt.show()