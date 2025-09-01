import pandas as pd
from pyod.models.iforest import IForest

# Load preprocessed features
features = pd.read_csv("processed_features.csv")

# Convert to numpy array for model
X = features.values

# Initialize Isolation Forest model
model = IForest()

# Train the model
model.fit(X)

# Predict anomalies: 0 = normal, 1 = anomaly
predictions = model.predict(X)

# Number of anomalies detected
num_anomalies = predictions.sum()
print(f"Anomalies detected: {num_anomalies} out of {len(X)} total records")

# Add prediction column to dataframe
features['anomaly'] = predictions

# Save results
features.to_csv("anomaly_results.csv", index=False)
print("Anomaly detection results saved to 'anomaly_results.csv'")

