def calculate_risk(threat_count):

    if threat_count < 5:
        return "LOW"

    elif threat_count < 15:
        return "MEDIUM"

    elif threat_count < 30:
        return "HIGH"

    else:
        return "CRITICAL"
    
