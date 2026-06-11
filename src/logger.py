import csv
import os

LOG_FILE = "../logs/location_history.csv"


def save_log(
    timestamp,
    latitude,
    longitude,
    speed,
    geofence_status,
    theft_status
):

    file_exists = os.path.exists(LOG_FILE)

    with open(
        LOG_FILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "timestamp",
                "latitude",
                "longitude",
                "speed",
                "geofence_status",
                "theft_status"
            ])

        writer.writerow([
            timestamp,
            latitude,
            longitude,
            speed,
            geofence_status,
            theft_status
        ])