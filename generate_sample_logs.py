import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Number of rows/logs to generate
num_logs = 1000

# Generate timestamps starting from now, going back
base_time = datetime.now()
timestamps = [base_time - timedelta(minutes=i) for i in range(num_logs)]

# Generate random IP address function
def random_ip():
    return f"192.168.{random.randint(0,255)}.{random.randint(1,254)}"

# Event types
events = ["login_success", "login_failure", "file_access", "port_scan", "data_exfiltration", "malware_detected"]

# Generate data
data = {
    "timestamp": timestamps,
    "source_ip": [random_ip() for _ in range(num_logs)],
    "destination_ip": [random_ip() for _ in range(num_logs)],
    "port": np.random.choice([22, 80, 443, 8080, 3306], size=num_logs),
    "event_type": np.random.choice(events, size=num_logs, p=[0.5,0.2,0.1,0.1,0.05,0.05]),
    "bytes_transferred": np.random.randint(100, 5000, size=num_logs)
}

df = pd.DataFrame(data)
df.to_csv("sample_logs.csv", index=False)
print("Sample logs generated: sample_logs.csv")

