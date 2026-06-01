from database.models import IncidentLog


def create_incident(
    db,
    incident_name,
    severity
):

    existing = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.incident_name == incident_name,
            IncidentLog.status == "OPEN"
        )
        .first()
    )

    if existing:
        return existing

    incident = IncidentLog(
        incident_name=incident_name,
        severity=severity,
        status="OPEN",
        assigned_to="SOC Analyst"
    )

    db.add(incident)

    return incident