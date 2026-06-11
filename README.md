## 🚗 IoT Vehicle Tracking & Theft Prevention System

---

## 📌 Overview

The IoT Vehicle Tracking & Theft Prevention System is a Python-based vehicle monitoring solution that simulates real-time GPS tracking, geofencing, theft detection, route visualization, and alert generation.

This project was developed as an IoT course project using a virtual simulation environment in VS Code. It demonstrates how modern vehicle security and fleet monitoring systems work without requiring physical hardware.

The system continuously generates GPS coordinates, monitors vehicle movement, detects suspicious activity, logs vehicle history, and displays real-time information through a Flask web dashboard.

---

## 🎯 Problem Statement

Vehicle theft and unauthorized vehicle movement are major concerns for personal vehicle owners, logistics companies, fleet operators, and school transportation systems.

Traditional vehicle monitoring systems require expensive GPS hardware and cloud subscriptions.

This project provides a low-cost simulated solution that demonstrates:

- Vehicle location tracking
- Geofence monitoring
- Theft detection
- Route visualization
- Alert generation
- Activity logging

using Python and web technologies.

---

## 🧩 Components Used

Software Components

- Python 3.x
- Flask
- Pandas
- Folium
- CSV Storage
- VS Code

Project Modules

- gps_simulator.py
- dashboard.py
- geofence.py
- theft_detector.py
- alerts.py
- logger.py
- map_generator.py
- tracker.py

---

## 🏗 System Architecture

GPS Simulator
      │
      ▼
vehicle_locations.csv
      │
      ▼
Tracker Engine
      │
      ├── Geofence Detection
      ├── Theft Detection
      ├── Alert Generation
      └── Logging
      │
      ▼
Flask Dashboard
      │
      ▼
User Monitoring Interface

---

## ✨ Features

Vehicle Tracking

- Real-time GPS coordinate simulation
- Vehicle location monitoring
- Route visualization

Geofence Monitoring

- Safe zone definition
- Boundary monitoring
- Distance calculation

Theft Detection

- Detects unauthorized movement
- Generates theft alerts
- Security monitoring

Alert System

- Security Alert
- System Normal Alert
- Dashboard notifications

Dashboard Monitoring

- Vehicle status
- GPS location
- Speed monitoring
- Google Maps integration

Data Logging

- CSV-based location storage
- Historical data logging
- Vehicle activity records

---

## ⚙️ Project Setup

Clone Repository

git clone https://github.com/keshkarsaloni-lab/IoT-Vehicle-Tracking-Theft-Prevention-System.git

Open Project

cd IoT-Vehicle-Tracking-Theft-Prevention-System

Install Dependencies

pip install -r requirements.txt

---

## ▶️ Project Execution

Terminal 1

Run GPS Simulator

python gps_simulator.py

Purpose:

- Generates GPS coordinates
- Simulates vehicle movement
- Stores data in CSV

---

Terminal 2

Run Dashboard

python dashboard.py

Open:

http://127.0.0.1:5000

Purpose:

- Displays vehicle information
- Shows security alerts
- Displays live map

---

## 📊 Dashboard Features

Dashboard displays:

- Timestamp
- Latitude
- Longitude
- Speed
- Vehicle Status
- Distance From Home
- Geofence Status
- Theft Status

Additional Features:

- Google Maps Button
- Live Route Map
- Recent Location History

---

## 📍 Sample Output

GPS Simulator Output

Time      : 2026-06-11 11:02:23
Latitude  : 19.075316
Longitude : 72.878475
Speed     : 54.72 km/h

Dashboard Output

Vehicle Status : Moving
Geofence Status : INSIDE
Theft Status : SAFE

Security Alert Output

SECURITY ALERT
THEFT DETECTED
Buzzer Status : ON

---

## 📸 Project Screenshots

### System Normal Dashboard
![System Normal](screenshots/system_normal.png)

### Latest Vehicle Data
![Vehicle Data](screenshots/vehicle_data.png)

### Recent Locations History
![Recent Locations](screenshots/recent_locations.png)

### Live Vehicle Map
![Live Vehicle Map](screenshots/live_vehicle_map.png)

---

## 🎥 Project Demo Video

[▶ Watch Demo Video](outputs/IoT_Vehicle_Tracking_Theft_Prevention_System.mp4)

---

```
📂Folder Structure

IoT-Vehicle-Tracking-Theft-Prevention-System/

├── dashboard/
│   └── vehicle_map.html

├── data/
│   └── vehicle_locations.csv

├── docs/

├── logs/
│   └── location_history.csv

├── outputs/
│   └── IoT_Vehicle_Tracking_Theft_Prevention_System.mp4

├── screenshots/
│   ├── system_normal.png
│   ├── vehicle_data.png
│   ├── recent_locations.png
│   └── live_vehicle_map.png

├── simulation/

├── src/
│   ├── alerts.py
│   ├── dashboard.py
│   ├── geofence.py
│   ├── gps_simulator.py
│   ├── logger.py
│   ├── map_generator.py
│   ├── theft_detector.py
│   └── tracker.py

├── .gitignore
├── README.md
└── requirements.txt

```

---

## 🚀 Future Improvements

- ESP32 Hardware Integration
- Real GPS Module Support
- MQTT Communication
- ThingSpeak Integration
- Blynk Dashboard
- Mobile Notifications
- SMS Alerts
- Email Alerts
- Cloud Database Integration
- Machine Learning Based Theft Prediction
- Android Application
- Fleet Management Dashboard

---

## 🎓 Learning Outcomes

This project demonstrates:

- IoT System Design
- GPS Tracking Concepts
- Geofencing
- Vehicle Security Systems
- Flask Web Development
- Data Logging
- Route Visualization
- Dashboard Development
- Python Programming
- Real-Time Monitoring Systems

---

## 📜 License

This project is developed for educational and academic purposes.

---

## 👩‍💻 Author

Saloni Keshkar

---