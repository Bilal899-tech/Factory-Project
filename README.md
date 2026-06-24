# 🏭 Factory Sensor Dashboard — Real-time Industrial Monitoring

> **Open Source Factory Project by Muhammad Bilal**

A full-stack industrial factory monitoring system with real-time sensor data, anomaly detection, live machine simulation, and interactive dashboards built with Python, NumPy, Pandas, and modern web technologies.

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [How It Works](#-how-it-works)
- [Machine Simulator](#-machine-simulator)
- [Dashboard](#-dashboard)
- [API Endpoints](#-api-endpoints)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 🚀 Features

- **Real-time Sensor Monitoring** — Temperature, Pressure, Speed, Vibration
- **Live Machine Simulator** — Interactive factory machine with rotating gears, gauges, and controls
- **Anomaly Detection** — Automatic detection of abnormal sensor readings
- **Power Regulator** — Drag-to-rotate dial for controlling machine power (0-100%)
- **Emergency Stop** — One-click emergency shutdown
- **Full Capacity Mode** — Instant 100% power activation
- **Live Dashboard** — Real-time charts, power reports, and capacity analysis
- **Data Analysis** — NumPy + Pandas powered statistical analysis
- **Beautiful UI** — Tailwind CSS, GSAP animations, Lenis smooth scroll
- **No Database Required** — Runs on pure Python HTTP server

---

## 🛠 Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.x (http.server) |
| **Data Processing** | NumPy, Pandas |
| **Frontend** | HTML5, Tailwind CSS (CDN) |
| **Charts** | Chart.js 4.4 |
| **Animations** | GSAP 3.12, ScrollTrigger |
| **Smooth Scroll** | Lenis 1.1 |
| **Data Format** | CSV, JSON |
| **Server** | Python HTTP Server (dual-port) |

---

## 📁 Project Structure

```
factory-sensor-project/
├── server.py                  # Main server (ports 9000 + 5000)
├── start.bat                  # Windows launcher
├── machine-simulator.html     # Interactive factory machine (port 9000)
├── dashboard.html             # Sensor dashboard (port 5000)
├── dashboard_template.html    # Dashboard template
├── generate_data.py           # Generate 10,080 rows of sensor data
├── analyze_sensors.py         # NumPy + Pandas analysis
├── build_dashboard.py         # Inject JSON into HTML template
├── factory_sensors.csv        # Generated sensor data
├── sensor_analysis.json       # Analysis results
├── numpy_basics.py            # NumPy tutorial
├── numpy_functions.py         # 40+ NumPy functions
├── numpy_demos.py             # 5 real-world demos
├── numpy_pandas_basics.py     # NumPy + Pandas basics
├── numpy_image_analysis.py    # Image analysis with NumPy
├── how_ai_sees_images.py      # Vision AI explained
└── README.md                  # This file
```

---

## ⚡ Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/Bilal899-tech/Factory-Project.git
cd Factory-Project

# Install dependencies (optional, for data generation)
pip install numpy pandas

# Generate sensor data
python generate_data.py

# Run analysis
python analyze_sensors.py

# Build dashboard
python build_dashboard.py

# Start the server
python server.py
```

### Or use the Windows launcher

```bash
# Double-click start.bat
```

### Open in Browser

| Page | URL | Description |
|------|-----|-------------|
| **Machine Simulator** | http://localhost:9000 | Interactive factory machine |
| **Dashboard** | http://localhost:5000 | Live sensor dashboard |

---

## 🔧 How It Works

### 1. Data Generation (`generate_data.py`)

Generates 10,080 rows (7 days × 24 hours × 60 minutes) of factory sensor data using NumPy random distributions with controlled anomalies.

### 2. Data Analysis (`analyze_sensors.py`)

Analyzes data using:
- **NumPy**: mean, std, median, polyfit, corrcoef
- **Pandas**: groupby, resample, filtering

### 3. Dashboard Building (`build_dashboard.py`)

Injects JSON analysis results into the HTML template.

### 4. Live Server (`server.py`)

Runs two HTTP servers simultaneously:
- **Port 9000**: Machine simulator with POST endpoint for sensor data
- **Port 5000**: Dashboard with GET endpoint for live data

Both servers share data in-memory via Python threading.

---

## 🏭 Machine Simulator

Interactive factory machine with:
- **5 rotating gears** with speed control
- **3 flowing pipes** with liquid animation
- **4 live gauges** (Temperature, Pressure, Speed, Vibration)
- **Real-time chart** tracking sensor history
- **Power regulator dial** (drag to adjust)
- **Preset buttons** (OFF, 25%, 50%, MAX)
- **Emergency stop** button
- **Full capacity** mode
- **Anomaly detection** with alert log
- **Live data stream** showing sensor readings

---

## 📊 Dashboard

Real-time sensor dashboard with:
- **Dataset Overview** — Total data points, date range, sensors monitored
- **Sensor Statistics** — Mean, std dev, median, min, max for each sensor
- **Anomaly Detection** — Count of abnormal readings per sensor
- **Hourly Readings** — Time-series chart of sensor values
- **Daily Averages** — Grouped daily statistics
- **24-Hour Pattern** — Hourly pattern analysis
- **Trend Analysis** — Linear trend lines
- **Correlation Matrix** — Sensor relationship analysis
- **Live Machine Data** — Real-time connection to machine simulator
- **Power Level** — Live power percentage with progress bar
- **Capacity Report** — Uptime, anomalies, efficiency

---

## 🔌 API Endpoints

### Machine (Port 9000)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/sensors` | Get current sensor data |
| POST | `/api/sensors` | Update sensor data |

### Dashboard (Port 5000)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/sensors` | Get current sensor data |

### Request/Response Format

```json
{
  "running": true,
  "power": 75,
  "temperature": 55.3,
  "pressure": 108.2,
  "speed": 1250,
  "vibration": 0.08,
  "anomalies": [],
  "timestamp": "2026-06-24T20:00:00.000Z"
}
```

---

## 📸 Screenshots

### Machine Simulator
- Interactive factory machine with rotating gears
- Live gauges showing temperature, pressure, speed, vibration
- Power regulator dial with preset buttons
- Real-time chart and anomaly detection

### Dashboard
- Clean white theme with green accents
- Statistical analysis cards
- Interactive Chart.js charts
- Live machine data connection

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Author

**Muhammad Bilal**

- GitHub: [@Bilal899-tech](https://github.com/Bilal899-tech)
- Project: [Factory-Project](https://github.com/Bilal899-tech/Factory-Project)

---

## 🙏 Support

If you find this project helpful, please give it a ⭐ star on GitHub!

---

**Keywords**: factory monitoring, sensor dashboard, industrial IoT, real-time monitoring, anomaly detection, Python dashboard, NumPy, Pandas, Chart.js, factory simulator, open source, Muhammad Bilal
