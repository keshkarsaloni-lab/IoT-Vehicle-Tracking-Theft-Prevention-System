from math import radians
from math import sin
from math import cos
from math import sqrt
from math import atan2

HOME_LAT = 19.0760
HOME_LON = 72.8777

SAFE_RADIUS = 1500


def calculate_distance(
    lat1,
    lon1,
    lat2,
    lon2
):

    R = 6371000

    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)

    a = (
        sin(dlat / 2) ** 2
        +
        cos(radians(lat1))
        *
        cos(radians(lat2))
        *
        sin(dlon / 2) ** 2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1 - a)
    )

    return R * c


def get_geofence_status(
    current_lat,
    current_lon
):

    distance = calculate_distance(
        HOME_LAT,
        HOME_LON,
        current_lat,
        current_lon
    )

    if distance <= SAFE_RADIUS:

        return (
            "SAFE",
            round(distance, 2)
        )

    else:

        return (
            "OUTSIDE SAFE ZONE",
            round(distance, 2)
        )