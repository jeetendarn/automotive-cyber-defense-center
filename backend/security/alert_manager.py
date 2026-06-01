from database.models import AlertLog
from datetime import datetime


def create_alert(db, alert_name, severity):

    alert = AlertLog(
        timestamp=str(datetime.now()),
        alert_name=alert_name,
        severity=severity,
        status="ACTIVE"
    )

    db.add(alert)

    return alert