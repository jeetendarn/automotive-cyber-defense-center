import random


def generate_attack():

    attack_type = random.choice([
        "OVERSPEED_ATTACK",
        "BRAKE_MANIPULATION",
        "INFOTAINMENT_ABUSE",
        "NORMAL"
    ])

    if attack_type == "OVERSPEED_ATTACK":

        return {
            "source_ecu": "Engine ECU",
            "can_id": "0x101",
            "message_type": "speed",
            "value": random.randint(130, 200)
        }

    elif attack_type == "BRAKE_MANIPULATION":

        return {
            "source_ecu": "Brake ECU",
            "can_id": "0x102",
            "message_type": "brake_pressure",
            "value": random.randint(90, 100)
        }

    elif attack_type == "INFOTAINMENT_ABUSE":

        return {
            "source_ecu": "Infotainment ECU",
            "can_id": "0x103",
            "message_type": "volume",
            "value": random.randint(95, 100)
        }

    else:

        return {
            "source_ecu": "Gateway ECU",
            "can_id": "0x104",
            "message_type": "network_status",
            "value": "HEALTHY"
        }