import pandas as pd

# Load the sample logs CSV
df = pd.read_csv("sample_logs.csv")

# Show the first few rows
print("First 5 log entries:")
print(df.head())

# Show summary information
print("\nData Summary:")
print(df.info())

# Describe numeric columns
print("\nStatistics for numeric columns:")
print(df.describe())

# Check event_type distribution
print("\nEvent type counts:")
print(df['event_type'].value_counts())

