import csv
import random
import time
import os
from datetime import datetime

latitude = 19.0760
longitude = 72.8777

CSV_FILE = "../data/vehicle_locations.csv"

# Create CSV file with header if it doesn't exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "timestamp",
            "latitude",
            "longitude",
            "speed"
        ])


def save_location(timestamp, lat, lon, speed):
    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            timestamp,
            round(lat, 6),
            round(lon, 6),
            round(speed, 2)
        ])


while True:

    # Simulate vehicle movement
    latitude += random.uniform(-0.0005, 0.0005)
    longitude += random.uniform(-0.0005, 0.0005)

    # Simulate vehicle speed
    speed = random.uniform(10, 60)

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    print("\n" + "=" * 50)
    print("GPS DATA")
    print("=" * 50)

    print(f"Time      : {timestamp}")
    print(f"Latitude  : {latitude:.6f}")
    print(f"Longitude : {longitude:.6f}")
    print(f"Speed     : {speed:.2f} km/h")

    save_location(
        timestamp,
        latitude,
        longitude,
        speed
    )

    time.sleep(5)