
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load data
df = pd.read_csv('snooze_log.csv', header=None, names=['timestamp'])
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['date'] = df['timestamp'].dt.date
df['hour'] = df['timestamp'].dt.hour

# Analyze snoozes per day
daily_counts = df.groupby('date').size()

# Basic stats
print(f"Total snoozes: {len(df)}")
print(f"Snoozes per day (avg): {daily_counts.mean():.2f}")

# Plot daily trend
plt.figure(figsize=(10,5))
daily_counts.plot(kind='bar')
plt.title('Snoozes per Day')
plt.xlabel('Date')
plt.ylabel('Snooze Count')
plt.tight_layout()
plt.show()
