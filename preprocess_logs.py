import pandas as pd
from sklearn.preprocessing import LabelEncoder
import joblib

# Load the data
df = pd.read_csv("sample_logs.csv")

# Display initial columns
print("Columns in the dataset:", df.columns)

# Convert categorical columns to numeric using Label Encoding
le_src = LabelEncoder()
df['source_ip_enc'] = le_src.fit_transform(df['source_ip'])

le_dst = LabelEncoder()
df['destination_ip_enc'] = le_dst.fit_transform(df['destination_ip'])

le_event = LabelEncoder()
df['event_type_enc'] = le_event.fit_transform(df['event_type'])

joblib.dump(le_src, 'le_source_ip.pkl')
joblib.dump(le_dst, 'le_destination_ip.pkl')
joblib.dump(le_event, 'le_event_type.pkl')

# Create feature dataset (drop original categorical fields)
features = df[['source_ip_enc', 'destination_ip_enc', 'port', 'event_type_enc', 'bytes_transferred']]

print("\nSample preprocessed feature data:")
print(features.head())

# Save processed features for next step
features.to_csv("processed_features.csv", index=False)
print("\nPreprocessed features saved as 'processed_features.csv'")

