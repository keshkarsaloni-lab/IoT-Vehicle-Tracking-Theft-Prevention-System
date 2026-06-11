from flask import Flask
import pandas as pd
import subprocess

from geofence import get_geofence_status
from theft_detector import detect_theft
from alerts import get_alert_message
from logger import save_log

app = Flask(__name__)

CSV_FILE = "../data/vehicle_locations.csv"


@app.route("/")
def dashboard():

    try:

        # Generate latest map
        subprocess.run(
            ["python", "map_generator.py"]
        )

        # Read GPS data
        df = pd.read_csv(CSV_FILE)

        latest = df.iloc[-1]

        # Vehicle Status

        status = "Moving"

        if latest["speed"] < 5:
            status = "Stopped"

        # Geofence Status

        geofence_status, distance = (
            get_geofence_status(
                latest["latitude"],
                latest["longitude"]
            )
        )

        # Theft Detection

        theft_detected = detect_theft(
            geofence_status,
            latest["speed"]
        )

        if theft_detected:
            theft_status = "THEFT DETECTED"
        else:
            theft_status = "SAFE"

        # Save History Log

        save_log(
            latest["timestamp"],
            latest["latitude"],
            latest["longitude"],
            latest["speed"],
            geofence_status,
            theft_status
        )

        # Alert Message

        alert_message = get_alert_message(
            theft_detected
        )

        # Alert Banner

        if theft_detected:

            alert_banner = f"""

            <div class="alert-danger">

                <h2>🚨 SECURITY ALERT</h2>

                <p>{alert_message}</p>

                <p><b>Buzzer Status:</b> ON</p>

            </div>

            """

        else:

            alert_banner = f"""

            <div class="alert-safe">

                <h2>✅ SYSTEM NORMAL</h2>

                <p>{alert_message}</p>

                <p><b>Buzzer Status:</b> OFF</p>

            </div>

            """

        # Google Maps Link

        map_link = (
            f"https://maps.google.com/?q="
            f"{latest['latitude']},"
            f"{latest['longitude']}"
        )

        html = f"""
        <html>

        <head>

            <title>Vehicle Tracking Dashboard</title>

            <meta http-equiv="refresh" content="5">

            <style>

                body {{
                    font-family: Arial, sans-serif;
                    margin: 40px;
                    background-color: #f4f4f4;
                }}

                .card {{
                    background: white;
                    padding: 20px;
                    border-radius: 10px;
                    margin-bottom: 20px;
                    box-shadow: 0px 2px 5px rgba(0,0,0,0.1);
                }}

                .alert-safe {{

                    background: #d4edda;
                    color: #155724;

                    padding: 15px;
                    border-radius: 8px;
                    margin-bottom: 20px;
                }}

                .alert-danger {{

                    background: #f8d7da;
                    color: #721c24;

                    padding: 15px;
                    border-radius: 8px;
                    margin-bottom: 20px;
                }}

                table {{
                    border-collapse: collapse;
                    width: 100%;
                    background: white;
                }}

                table, th, td {{
                    border: 1px solid #ddd;
                }}

                th {{
                    background-color: #f2f2f2;
                }}

                th, td {{
                    padding: 10px;
                    text-align: center;
                }}

                .btn {{
                    display: inline-block;
                    padding: 10px 15px;
                    background-color: #007bff;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                    margin-right: 10px;
                }}

            </style>

        </head>

        <body>

            <h1>🚗 Vehicle Tracking Dashboard</h1>

            {alert_banner}

            <div class="card">

                <h2>Latest Vehicle Data</h2>

                <p><b>Timestamp:</b> {latest['timestamp']}</p>

                <p><b>Latitude:</b> {latest['latitude']}</p>

                <p><b>Longitude:</b> {latest['longitude']}</p>

                <p><b>Speed:</b> {latest['speed']} km/h</p>

                <p><b>Status:</b> {status}</p>

                <p>
                <b>Distance From Home:</b>
                {distance} meters
                </p>

                <p>
                <b>Geofence Status:</b>
                {geofence_status}
                </p>

                <p>
                <b>Theft Status:</b>
                {theft_status}
                </p>

                <a class="btn"
                   href="{map_link}"
                   target="_blank">
                   Open Google Maps
                </a>

                <a class="btn"
                   href="/map"
                   target="_blank">
                   Open Live Vehicle Map
                </a>

            </div>

            <div class="card">

                <h2>Recent Locations (Last 10 Records)</h2>

                {df.tail(10).to_html(index=False)}

            </div>

        </body>

        </html>
        """

        return html

    except Exception as e:

        return f"""

        <h2>No GPS Data Available</h2>

        <p>Error: {e}</p>

        """


@app.route("/map")
def map_view():

    with open(
        "../dashboard/vehicle_map.html",
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


if __name__ == "__main__":
    app.run(debug=True)