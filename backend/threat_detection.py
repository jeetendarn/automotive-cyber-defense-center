def detect_threat(message):

    threats = []

    try:
        value = int(message["value"])
        message_type = message["message_type"]

        if message_type == "speed" and value > 100:
            threats.append("High Speed Anomaly")

        elif message_type == "brake_pressure" and value < 20:
            threats.append("Brake System Anomaly")

        elif message_type == "volume" and value > 90:
            threats.append("Infotainment Abuse")

    except:
        pass

    return threats