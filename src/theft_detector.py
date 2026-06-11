def detect_theft(
    geofence_status,
    speed
):

    if (
        geofence_status == "OUTSIDE SAFE ZONE"
        and
        speed > 5
    ):

        return True

    return False