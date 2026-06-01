def calculate_ecu_risk(messages, threats):

    """
    SOC logic:
    - more speed violations → high risk Engine ECU
    - brake attacks → safety critical
    - infotainment abuse → medium risk
    """

    risk = {
        "Engine ECU": 0,
        "Brake ECU": 0,
        "Infotainment ECU": 0,
        "Gateway ECU": 0
    }

    # STEP 1: analyze threats
    for t in threats:

        ecu = t.source_ecu

        if t.threat_type == "OVERSPEED_ATTACK":
            risk[ecu] += 40

        elif t.threat_type == "BRAKE_MANIPULATION_ATTACK":
            risk[ecu] += 50

        elif t.threat_type == "INFOTAINMENT_ABUSE":
            risk[ecu] += 20

    # STEP 2: normalize 0–100
    for ecu in risk:
        if risk[ecu] > 100:
            risk[ecu] = 100

    return risk