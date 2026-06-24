"""
Step 1: Generate Factory Sensor CSV Data
Run: python generate_data.py
Output: factory_sensors.csv
"""

import numpy as np
import pandas as pd

np.random.seed(42)

# Generate 7 days of sensor data (every minute)
total_minutes = 7 * 24 * 60  # 10,080 rows

timestamps = pd.date_range(start='2026-01-01', periods=total_minutes, freq='1min')

# Temperature: normal 45°C ± 3, with some spikes
temperature = np.random.normal(45, 3, total_minutes)
# Add abnormal spikes (machine overheating)
spike_indices = np.random.choice(total_minutes, 50, replace=False)
temperature[spike_indices] = np.random.uniform(65, 85, 50)

# Pressure: normal 101.3 kPa ± 2
pressure = np.random.normal(101.3, 2, total_minutes)
pressure_spikes = np.random.choice(total_minutes, 30, replace=False)
pressure[pressure_spikes] = np.random.uniform(115, 130, 30)

# Speed: normal 1200 RPM ± 50
speed = np.random.normal(1200, 50, total_minutes)
speed_drops = np.random.choice(total_minutes, 40, replace=False)
speed[speed_drops] = np.random.uniform(800, 950, 40)

# Vibration: normal 0.05 ± 0.02
vibration = np.random.normal(0.05, 0.02, total_minutes)
vibration_spikes = np.random.choice(total_minutes, 25, replace=False)
vibration[vibration_spikes] = np.random.uniform(0.15, 0.30, 25)

# Create DataFrame
df = pd.DataFrame({
    'Timestamp': timestamps,
    'Temperature': np.round(temperature, 1),
    'Pressure': np.round(pressure, 1),
    'Speed': np.round(speed, 0).astype(int),
    'Vibration': np.round(vibration, 4)
})

# Save CSV
df.to_csv('factory_sensors.csv', index=False)
print(f"Generated: factory_sensors.csv")
print(f"Rows: {len(df)}")
print(f"Date range: {df['Timestamp'].min()} to {df['Timestamp'].max()}")
print(f"\nSample:")
print(df.head(10))
