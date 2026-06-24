"""
Step 2: Analyze Sensor Data with NumPy + Pandas
Run: python analyze_sensors.py
Input: factory_sensors.csv
Output: sensor_analysis.json (for dashboard)
"""

import numpy as np
import pandas as pd
import json

print("=" * 60)
print("FACTORY SENSOR DATA ANALYSIS")
print("=" * 60)

# ============================================
# LOAD DATA (Pandas)
# ============================================
df = pd.read_csv('factory_sensors.csv', parse_dates=['Timestamp'])
print(f"\nLoaded: {len(df)} rows")
print(f"Date range: {df['Timestamp'].min()} to {df['Timestamp'].max()}")

# ============================================
# 1. BASIC STATISTICS (NumPy)
# ============================================
print("\n[1] BASIC STATISTICS")
print("-" * 40)

sensors = ['Temperature', 'Pressure', 'Speed', 'Vibration']
stats = {}

for sensor in sensors:
    values = df[sensor].values  # NumPy array
    stats[sensor] = {
        'mean': round(float(np.mean(values)), 2),
        'std': round(float(np.std(values)), 2),
        'min': round(float(np.min(values)), 2),
        'max': round(float(np.max(values)), 2),
        'median': round(float(np.median(values)), 2),
        'q25': round(float(np.percentile(values, 25)), 2),
        'q75': round(float(np.percentile(values, 75)), 2),
    }
    print(f"\n{sensor}:")
    print(f"  Mean:   {stats[sensor]['mean']}")
    print(f"  Std:    {stats[sensor]['std']}")
    print(f"  Min:    {stats[sensor]['min']}")
    print(f"  Max:    {stats[sensor]['max']}")
    print(f"  Median: {stats[sensor]['median']}")

# ============================================
# 2. FIND ANOMALIES (NumPy)
# ============================================
print("\n[2] ANOMALY DETECTION")
print("-" * 40)

anomaly_thresholds = {
    'Temperature': 55,    # Above 55°C = abnormal
    'Pressure': 110,      # Above 110 kPa = abnormal
    'Speed': 1000,        # Below 1000 RPM = abnormal
    'Vibration': 0.10     # Above 0.10 = abnormal
}

anomalies = {}
for sensor, threshold in anomaly_thresholds.items():
    if sensor == 'Speed':
        abnormal = df[df[sensor] < threshold]
    else:
        abnormal = df[df[sensor] > threshold]
    anomalies[sensor] = len(abnormal)
    pct = len(abnormal) / len(df) * 100
    print(f"{sensor}: {len(abnormal)} anomalies ({pct:.2f}%)")

# ============================================
# 3. HOURLY AVERAGES (Pandas + NumPy)
# ============================================
print("\n[3] HOURLY AVERAGES")
print("-" * 40)

df['Hour'] = df['Timestamp'].dt.hour
hourly = df.groupby('Hour')[sensors].mean().round(2)

print(hourly.head(6).to_string())

# ============================================
# 4. DAILY AVERAGES (Pandas)
# ============================================
print("\n[4] DAILY AVERAGES")
print("-" * 40)

df['Date'] = df['Timestamp'].dt.date
daily = df.groupby('Date')[sensors].mean().round(2)

print(daily.to_string())

# ============================================
# 5. CORRELATION MATRIX (NumPy)
# ============================================
print("\n[5] CORRELATION MATRIX")
print("-" * 40)

corr = df[sensors].corr().round(3)
print(corr.to_string())

# ============================================
# 6. TREND ANALYSIS (NumPy)
# ============================================
print("\n[6] TREND ANALYSIS (Linear Regression)")
print("-" * 40)

trends = {}
for sensor in sensors:
    x = np.arange(len(df))
    y = df[sensor].values
    # Linear regression: y = mx + b
    m, b = np.polyfit(x, y, 1)
    trends[sensor] = {
        'slope': round(float(m), 6),
        'direction': 'increasing' if m > 0 else 'decreasing'
    }
    print(f"{sensor}: {trends[sensor]['direction']} (slope: {m:.6f})")

# ============================================
# 7. PERCENTILE DISTRIBUTION (NumPy)
# ============================================
print("\n[7] PERCENTILE DISTRIBUTION")
print("-" * 40)

percentiles = {}
for sensor in sensors:
    values = df[sensor].values
    percentiles[sensor] = {
        'p5': round(float(np.percentile(values, 5)), 2),
        'p25': round(float(np.percentile(values, 25)), 2),
        'p50': round(float(np.percentile(values, 50)), 2),
        'p75': round(float(np.percentile(values, 75)), 2),
        'p95': round(float(np.percentile(values, 95)), 2),
    }
    print(f"{sensor}: P5={percentiles[sensor]['p5']}, P50={percentiles[sensor]['p50']}, P95={percentiles[sensor]['p95']}")

# ============================================
# SAVE JSON FOR DASHBOARD
# ============================================
# Sample hourly data for charts (every hour, all 7 days)
hourly_sample = df.set_index('Timestamp')[sensors].resample('1h').mean().round(2)
hourly_sample = hourly_sample.dropna()

chart_data = {
    'timestamps': [str(t) for t in hourly_sample.index],
    'temperature': hourly_sample['Temperature'].tolist(),
    'pressure': hourly_sample['Pressure'].tolist(),
    'speed': hourly_sample['Speed'].tolist(),
    'vibration': hourly_sample['Vibration'].tolist(),
}

# Daily averages for bar chart
daily_data = {
    'dates': [str(d) for d in daily.index],
    'temperature': daily['Temperature'].tolist(),
    'pressure': daily['Pressure'].tolist(),
    'speed': daily['Speed'].tolist(),
    'vibration': daily['Vibration'].tolist(),
}

# Hourly averages for line chart
hourly_avg_data = {
    'hours': [f"{h}:00" for h in hourly.index],
    'temperature': hourly['Temperature'].tolist(),
    'pressure': hourly['Pressure'].tolist(),
    'speed': hourly['Speed'].tolist(),
    'vibration': hourly['Vibration'].tolist(),
}

output = {
    'total_rows': len(df),
    'date_range': f"{df['Timestamp'].min().date()} → {df['Timestamp'].max().date()}",
    'stats': stats,
    'anomalies': anomalies,
    'trends': trends,
    'percentiles': percentiles,
    'correlation': corr.to_dict(),
    'chart_data': chart_data,
    'daily_data': daily_data,
    'hourly_avg_data': hourly_avg_data,
}

with open('sensor_analysis.json', 'w') as f:
    json.dump(output, f, indent=2, default=str)

print("\n" + "=" * 60)
print("SAVED: sensor_analysis.json")
print("=" * 60)
