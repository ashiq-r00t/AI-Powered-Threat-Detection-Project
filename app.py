from flask import Flask, render_template
import pandas as pd
import joblib

app = Flask(__name__)

@app.route('/')
def index():
    # Load anomaly results
    df = pd.read_csv("anomaly_results.csv")

    # Load the encoders
    le_src = joblib.load('le_source_ip.pkl')
    le_event = joblib.load('le_event_type.pkl')

    # Decode encoded columns
    df['source_ip'] = le_src.inverse_transform(df['source_ip_enc'])
    df['event_type'] = le_event.inverse_transform(df['event_type_enc'])
    
    # Summary stats
    counts = df['anomaly'].value_counts().rename({0: 'Normal', 1: 'Anomaly'})
    total = len(df)
    anomalies = counts.get('Anomaly', 0)
    normal = counts.get('Normal', 0)
    
    # Latest 10 anomalies
    latest_anomalies = df[df['anomaly'] == 1].tail(10)[['source_ip', 'event_type', 'bytes_transferred']].to_dict(orient='records')
    
    return render_template('index.html', total=total, anomalies=anomalies, normal=normal, latest_anomalies=latest_anomalies)

if __name__ == '__main__':
    app.run(debug=True)

