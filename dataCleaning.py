import pandas as pd 
import json

f = open('data_daily.json')
data = json.load(f)
df = pd.DataFrame.from_dict(data["Time Series (Digital Currency Daily)"], orient='index')
print(df.shape)
# Convert columns to numeric
df = df.apply(pd.to_numeric, errors='coerce')

# Find missing values
missing_values = df.isnull().sum()

# Remove outliers using IQR method
Q1 = df.quantile(0.25)
Q3 = df.quantile(0.75)
IQR = Q3 - Q1

# Define outlier criteria
outliers = ((df < (Q1 - 1.5 * IQR)) | (df > (Q3 + 1.5 * IQR)))

# Count the number of outliers in each column
outlier_counts = outliers.sum()

# Remove outliers
# df_cleaned = df[~outliers.any(axis=1)]

print("Missing values in each column:")
print(missing_values)
print("\nNumber of outliers in each column:")
print(outlier_counts)

