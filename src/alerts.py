def get_alert_message(theft_detected):

    if theft_detected:

        return (
            "🚨 ALERT: Possible Vehicle Theft Detected!"
        )

    return (
        "✅ Vehicle Operating Normally"
    )