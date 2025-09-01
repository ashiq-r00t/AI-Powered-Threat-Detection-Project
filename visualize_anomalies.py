import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load anomaly results
df = pd.read_csv("anomaly_results.csv")

# Count anomalies and normal events
counts = df['anomaly'].value_counts().rename({0: 'Normal', 1: 'Anomaly'})

# Plot counts as bar chart
sns.barplot(x=counts.index, y=counts.values)
plt.title("Anomaly vs Normal Events Count")
plt.ylabel("Number of Records")
plt.xlabel("Event Type")
plt.show()

# Optional: Plot distribution of bytes_transferred by anomaly status
plt.figure(figsize=(10,6))
sns.boxplot(x='anomaly', y='bytes_transferred', data=df)
plt.title("Bytes Transferred by Anomaly Status")
plt.xlabel("Anomaly (0=Normal, 1=Anomaly)")
plt.ylabel("Bytes Transferred")
plt.show()

