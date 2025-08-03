import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

input_folder = 'data'
input_path = os.path.join('..', input_folder, 'sample.csv')

# Optional: for plot styling
sns.set(style="whitegrid")

df = pd.read_csv(input_path)
df['date'] = pd.to_datetime(df['date'])
df.sort_values('date', inplace=True)
df.head()

print("Summary Statistics:")
print(df['INR'].describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDate Range:", df['date'].min(), "to", df['date'].max())

plt.figure(figsize=(12, 6))
plt.plot(df['date'], df['INR'], color='royalblue')
plt.title('EUR to INR Exchange Rate Over Time')
plt.xlabel('Date')
plt.ylabel('INR Value')
plt.tight_layout()
plt.show()

df['rolling_mean_30'] = df['INR'].rolling(window=30).mean()

plt.figure(figsize=(12, 6))
plt.plot(df['date'], df['INR'], label='Daily', alpha=0.5)
plt.plot(df['date'], df['rolling_mean_30'], label='30-day Rolling Avg', color='red')
plt.title('EUR to INR with 30-Day Moving Average')
plt.legend()
plt.tight_layout()
plt.show()

df['daily_pct_change'] = df['INR'].pct_change() * 100

plt.figure(figsize=(12, 4))
plt.plot(df['date'], df['daily_pct_change'], color='orange')
plt.axhline(0, color='black', linestyle='--')
plt.title('Daily % Change in Exchange Rate')
plt.ylabel('% Change')
plt.tight_layout()
plt.show()

print("Volatility (Std Dev):", df['daily_pct_change'].std().round(4), "%")

df['month'] = df['date'].dt.month_name()

plt.figure(figsize=(10, 6))
sns.boxplot(x='month', y='INR', data=df, order=[
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
])
plt.xticks(rotation=45)
plt.title('Monthly Distribution of EUR to INR Exchange Rate')
plt.tight_layout()
plt.show()


df['weekday'] = df['date'].dt.day_name()

plt.figure(figsize=(10, 5))
sns.boxplot(x='weekday', y='INR', data=df,
            order=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])
plt.title('Weekday-wise EUR to INR Trends')
plt.tight_layout()
plt.show()


plt.figure(figsize=(10, 5))
sns.boxplot(df['INR'], color='lightblue')
plt.title('Outlier Detection in Exchange Rate')
plt.show()


# If your dataset has multiple target currencies (e.g., USD to INR, EUR, GBP...)
# Assuming 'INR', 'EUR', 'GBP' etc. are columns

correlation = df[['INR', 'GBP']].corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm')
