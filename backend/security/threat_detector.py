def detect_threat(source_ecu, message_type, value):

    try:

        value = int(value)

        if message_type == "speed" and value > 40:
            return "OVERSPEED_ATTACK"

        elif message_type == "brake_pressure" and value > 50:
            return "BRAKE_MANIPULATION_ATTACK"

        elif message_type == "volume" and value > 10:
            return "INFOTAINMENT_ABUSE"

    except:
        pass

    return None