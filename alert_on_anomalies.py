import pandas as pd

# Load anomaly results
df = pd.read_csv("anomaly_results.csv")

# Filter anomalies
anomalies = df[df['anomaly'] == 1]

# Check and alert
if not anomalies.empty:
    print(f"Alert! {len(anomalies)} anomalies detected:")
    for idx, row in anomalies.iterrows():
        print(f" - Record {idx}: Event Type={row['event_type_enc']}, Source IP={row['source_ip_enc']}, Bytes={row['bytes_transferred']}")
else:
    print("No anomalies detected.")

