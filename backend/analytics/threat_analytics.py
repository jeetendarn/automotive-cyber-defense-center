from database.models import ThreatLog

def get_threat_summary(db):

    threats = db.query(ThreatLog).all()

    result = {
        "OVERSPEED_ATTACK": 0,
        "BRAKE_MANIPULATION_ATTACK": 0,
        "INFOTAINMENT_ABUSE": 0,
        "AI_SPEED_ANOMALY": 0
    }

    for t in threats:

        if t.threat_type in result:
            result[t.threat_type] += 1

    return result