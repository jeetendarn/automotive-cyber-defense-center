from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from database.case_history import add_case_event
from database.models import CANLog
from simulators.can_generator import generate_can_data
from database.models import ThreatLog
from database.db import engine, Base, SessionLocal
from security.threat_detector import detect_threat
from database.models import ThreatLog
from simulators.attack_simulator import generate_attack
from core.threat_engine import calculate_ecu_risk
from security.risk_engine import calculate_risk
from security.threat_intelligence import THREAT_DB
from security.alert_manager import create_alert
from database.models import AlertLog
from database.models import IncidentLog
from ai.anomaly_detector import detect_anomaly
from analytics.threat_analytics import get_threat_summary
from fastapi import WebSocket
from fastapi import WebSocketDisconnect
import asyncio
from security.incident_manager import create_incident
from fastapi.staticfiles import StaticFiles
from fastapi import Body
from database.models import CaseNote
from pydantic import BaseModel
from database.case_history import CASE_HISTORY

templates = Jinja2Templates(
    directory="templates"
)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Automotive Cyber Defense Center"
)
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)
class ConnectionManager:

    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket: WebSocket):

        await websocket.accept()

        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):

        self.active_connections.remove(websocket)

    async def broadcast(self, message):

        for connection in self.active_connections:

            await connection.send_json(message)


manager = ConnectionManager()

# @app.get("/soc", response_class=HTMLResponse)
# def soc_home(request: Request):

#     return templates.TemplateResponse(
#         request=request,
#         name="soc.html",
#         context={}
#     )

class CaseNoteRequest(BaseModel):
    analyst: str
    note: str

@app.post("/case/{incident_id}/note")
def add_case_note(
    incident_id: int,
    data: CaseNoteRequest
):

    db = SessionLocal()

    note = CaseNote(
        incident_id=incident_id,
        analyst=data.analyst,
        note=data.note
    )

    db.add(note)

    db.commit()

    db.close()

    return {
        "message": "Note added"
    }
    add_case_event(
        incident_id,
        analyst,
        note
    )

@app.get("/timeline/all")
def enterprise_timeline():

    db = SessionLocal()

    timeline = []

    # Threats
    threats = (
        db.query(ThreatLog)
        .order_by(ThreatLog.id.desc())
        .limit(20)
        .all()
    )

    for t in threats:

        timeline.append({
            "type": "THREAT",
            "title": t.threat_type,
            "severity": t.severity,
            "time": str(t.id),
            "description":
                f"{t.source_ecu}"
        })

    # Alerts
    alerts = (
        db.query(AlertLog)
        .order_by(AlertLog.id.desc())
        .limit(20)
        .all()
    )

    for a in alerts:

        timeline.append({
            "type": "ALERT",
            "title": a.alert_name,
            "severity": a.severity,
            "time": str(a.timestamp),
            "description":
                "SOC Alert Triggered"
        })

    # Incidents
    incidents = (
        db.query(IncidentLog)
        .order_by(IncidentLog.id.desc())
        .limit(20)
        .all()
    )

    for i in incidents:

        timeline.append({
            "type": "INCIDENT",
            "title": i.incident_name,
            "severity": i.severity,
            "time": str(i.id),
            "description":
                f"Status: {i.status}"
        })

    # Case Notes
    for incident_id, notes in CASE_HISTORY.items():

        for note in notes:

            timeline.append({

                "type": "CASE_NOTE",

                "title":
                    note["analyst"],

                "severity":
                    "INFO",

                "time":
                    note["timestamp"],

                "description":
                    note["note"]
            })

    db.close()

    timeline.sort(
        key=lambda x: str(x["time"]),
        reverse=True
    )

    return timeline[:100]

@app.get(
    "/soc/timeline",
    response_class=HTMLResponse
)
def timeline_page(
    request: Request
):

    return templates.TemplateResponse(
        "soc/timeline.html",
        {
            "request": request
        }
    )


@app.get(
    "/soc/cases",
    response_class=HTMLResponse
)
def cases_page(request: Request):

    return templates.TemplateResponse(
        "soc/cases.html",
        {
            "request": request
        }
    )

@app.get(
    "/incident/{id}/assign"
)
def assign_case(
    id:int,
    analyst:str
):

    db = SessionLocal()

    incident = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.id == id
        )
        .first()
    )

    if incident:

        incident.owner = analyst

        db.commit()

    db.close()

    return {
        "message":"Assigned"
    }

@app.get(
    "/incident/{id}/priority"
)
def update_priority(
    id:int,
    priority:str
):

    db = SessionLocal()

    incident = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.id == id
        )
        .first()
    )

    if incident:

        incident.priority = priority

        db.commit()

    db.close()

    return {
        "message":"Priority Updated"
    }

@app.get("/case/{incident_id}/history")
def case_history(
    incident_id: int
):

    db = SessionLocal()

    notes = (
        db.query(CaseNote)
        .filter(
            CaseNote.incident_id ==
            incident_id
        )
        .all()
    )

    result = []

    for n in notes:

        result.append({

            "analyst": n.analyst,

            "note": n.note,

            "timestamp":
            str(n.timestamp)

        })

    db.close()

    return result


@app.get("/soc", response_class=HTMLResponse)
def soc_home(request: Request):

    return templates.TemplateResponse(
        "soc/home.html",
        {
            "request": request
        }
    )

@app.get("/soc/threats",
    response_class=HTMLResponse
)
def threat_page(request: Request):

    return templates.TemplateResponse(
        "soc/threats.html",
        {
            "request": request
        }
    )

@app.get(
    "/soc/incidents",
    response_class=HTMLResponse
)
def incidents_page(request: Request):

    return templates.TemplateResponse(
        "soc/incidents.html",
        {
            "request": request
        }
    )

@app.get(
    "/soc/alerts",
    response_class=HTMLResponse
)
def alerts_page(request: Request):

    return templates.TemplateResponse(
        "soc/alerts.html",
        {
            "request": request
        }
    )

@app.get(
    "/soc/risk",
    response_class=HTMLResponse
)
def risk_page(request: Request):

    return templates.TemplateResponse(
        "soc/risk.html",
        {
            "request": request
        }
    )


@app.get(
    "/soc/analytics",
    response_class=HTMLResponse
)
def analytics_page(request: Request):

    return templates.TemplateResponse(
        "soc/analytics.html",
        {
            "request": request
        }
    )

@app.get(
    "/soc/settings",
    response_class=HTMLResponse
)
def settings_page(request: Request):

    return templates.TemplateResponse(
        "soc/settings.html",
        {
            "request": request
        }
    )


@app.get(
    "/soc/can",
    response_class=HTMLResponse
)
def can_page(request: Request):

    return templates.TemplateResponse(
        "soc/can.html",
        {
            "request": request
        }
    )
# @app.get("/executive", response_class=HTMLResponse)
# def executive_dashboard(request: Request):

#     return templates.TemplateResponse(
#         "executive_dashboard.html",
#         {
#             "request": request
#         }
#     )

@app.get("/soc", response_class=HTMLResponse)
def soc_home(request: Request):

    return templates.TemplateResponse(
        "soc/home.html",
        {
            "request": request
        }
    )

@app.get("/timeline")
def timeline():

    db = SessionLocal()

    alerts = (
        db.query(AlertLog)
        .order_by(AlertLog.id.desc())
        .limit(50)
        .all()
    )

    result = []

    for a in alerts:

        result.append({
            "time": a.timestamp,
            "event": a.alert_name,
            "severity": a.severity
        })

    db.close()

    return result


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await manager.connect(websocket)

    try:

        while True:

            await asyncio.sleep(1)

    except WebSocketDisconnect:

        manager.disconnect(websocket)


@app.get("/mitre-mapping")
def mitre_mapping():

    return MITRE_MAP

MITRE_MAP = {

    "OVERSPEED_ATTACK":
        "Impact",

    "BRAKE_MANIPULATION_ATTACK":
        "Impair Process Control",

    "INFOTAINMENT_ABUSE":
        "Privilege Escalation",

    "AI_SPEED_ANOMALY":
        "Behavioral Anomaly"
}

@app.get("/analytics/dashboard")
def dashboard_analytics():

    db = SessionLocal()

    return {
        "total_can_messages":
            db.query(CANLog).count(),

        "total_threats":
            db.query(ThreatLog).count(),

        "total_alerts":
            db.query(AlertLog).count(),

        "total_incidents":
            db.query(IncidentLog).count(),

        "risk_level":
            calculate_risk(
                db.query(ThreatLog).count()
            )
    }

@app.get("/executive-report")
def executive_report():

    db = SessionLocal()

    total_threats = db.query(ThreatLog).count()

    total_incidents = db.query(IncidentLog).count()

    total_alerts = db.query(AlertLog).count()

    risk = calculate_risk(total_threats)

    db.close()

    return {
        "organization": "Automotive Cyber Defense Center",
        "total_threats": total_threats,
        "total_alerts": total_alerts,
        "total_incidents": total_incidents,
        "risk_level": risk
    }

@app.get("/analytics/ecu-risk")
def ecu_risk():

    db = SessionLocal()

    threats = db.query(ThreatLog).all()

    result = {}

    for t in threats:

        if t.source_ecu not in result:
            result[t.source_ecu] = 0

        result[t.source_ecu] += 1

    db.close()

    return result

@app.get("/analytics/threats")
def threat_analytics():

    db = SessionLocal()

    data = get_threat_summary(db)

    db.close()

    return data

@app.get("/health")
def health():
    return {
        "message": "Automotive Cyber Defense Center Running"
    }

@app.get("/can-data")
def can_data():
    return generate_can_data()

@app.get("/can-logs")
def get_logs():

    db = SessionLocal()

    logs = db.query(CANLog).all()

    result = []

    for log in logs:

        result.append({
            "id": log.id,
            "source_ecu": log.source_ecu,
            "can_id": log.can_id,
            "message_type": log.message_type,
            "value": log.value
        })

    db.close()

    return result


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):

    db = SessionLocal()

    messages = (
        db.query(CANLog)
        .order_by(CANLog.id.desc())
        .limit(20)
        .all()
    )

    total_messages = db.query(CANLog).count()

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "messages": messages,
            "total_messages": total_messages
        }
    )

@app.get("/threats")
def get_threats():

    db = SessionLocal()

    threats = db.query(ThreatLog).all()

    result = []

    for threat in threats:

        result.append({
            "id": threat.id,
            "source_ecu": threat.source_ecu,
            "can_id": threat.can_id,
            "threat_type": threat.threat_type,
            "severity": threat.severity
        })

    db.close()

    return result

@app.get("/incidents")
def get_incidents():

    db = SessionLocal()

    incidents = (
        db.query(IncidentLog)
        .order_by(
            IncidentLog.id.desc()
        )
        .all()
    )

    result = []

    for i in incidents:

        result.append({
            "id": i.id,
            "incident_name": i.incident_name,
            "severity": i.severity,
            "status": i.status,
            "assigned_to": i.assigned_to
        })

    db.close()

    return result

@app.get("/incident-summary")
def incident_summary():

    db = SessionLocal()

    total = db.query(
        IncidentLog
    ).count()

    open_count = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.status == "OPEN"
        )
        .count()
    )

    db.close()

    return {
        "total_incidents": total,
        "open_incidents": open_count
    }
@app.get("/incident/{incident_id}/assign")
def assign_incident(
    incident_id:int,
    analyst:str
):

    db = SessionLocal()

    incident = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.id == incident_id
        )
        .first()
    )

    if incident:

        incident.assigned_to = analyst

        db.commit()

        add_case_event(
            incident_id,
            analyst,
            f"Incident assigned to {analyst}"
        )

    db.close()

    return {
        "message":"Assigned"
    }

@app.get("/incident/{incident_id}/status")
def update_incident_status(
    incident_id: int,
    status: str
):

    db = SessionLocal()

    incident = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.id == incident_id
        )
        .first()
    )

    if not incident:

        db.close()

        return {
            "error": "Incident not found"
        }

    incident.status = status
    add_case_event(
    incident_id,
    "SYSTEM",
    f"Status changed to {status}"
)

    db.commit()

    db.close()

    return {
        "message": "Incident updated",
        "status": status
    }

@app.get("/case/{incident_id}/history")
def case_history(
    incident_id:int
):

    return CASE_HISTORY.get(
        incident_id,
        []
    )


@app.get("/soc-metrics")
def soc_metrics():

    db = SessionLocal()

    open_incidents = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.status == "OPEN"
        )
        .count()
    )

    closed_incidents = (
        db.query(IncidentLog)
        .filter(
            IncidentLog.status == "CLOSED"
        )
        .count()
    )

    total_alerts = (
        db.query(AlertLog)
        .count()
    )

    total_threats = (
        db.query(ThreatLog)
        .count()
    )

    db.close()

    return {
        "open_incidents": open_incidents,
        "closed_incidents": closed_incidents,
        "total_alerts": total_alerts,
        "total_threats": total_threats
    }


@app.get("/analytics/mitre")
def mitre_analytics():

    db = SessionLocal()

    threats = db.query(
        ThreatLog
    ).all()

    result = {}

    for t in threats:

        tactic = MITRE_MAP.get(
            t.threat_type,
            "Unknown"
        )

        result[tactic] = (
            result.get(tactic, 0) + 1
        )

    db.close()

    return result

@app.get("/analytics/trends")
def threat_trends():

    db = SessionLocal()

    total = db.query(
        ThreatLog
    ).count()

    db.close()

    return {
        "today": total
    }

@app.get("/generate-can")
def generate_can():

    data = generate_can_data()

    db = SessionLocal()

    for message in data:

        # 1. Save CAN log
        log = CANLog(
            source_ecu=message["source_ecu"],
            can_id=message["can_id"],
            message_type=message["message_type"],
            value=str(message["value"])
        )
        db.add(log)

        # 2. RUN THREAT DETECTION (NEW PART)
        threat = detect_threat(
            message["source_ecu"],
            message["message_type"],
            message["value"]
        )

        if message["message_type"] == "speed":

            is_anomaly = detect_anomaly(
                int(message["value"])
            )

            if is_anomaly:

                print(
                    "AI ANOMALY DETECTED:",
                    message["value"]
                )
            if threat:

                threat_log = ThreatLog(
                    source_ecu=message["source_ecu"],
                    can_id=message["can_id"],
                    threat_type=threat,
                    severity="HIGH"
                )

                db.add(threat_log)

                create_alert(
                    db,
                    threat,
                    "HIGH"
                )

                create_incident(
                    db,
                    threat,
                    "HIGH"
                )

                # try:
                #     asyncio.create_task(
                #         manager.broadcast({
                #             "event": "THREAT",
                #             "source_ecu": message["source_ecu"],
                #             "threat_type": threat,
                #             "severity": "HIGH"
                #         })
                #     )
                # except:
                #     pass


           
            if threat:

   

                try:

               

                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)

                    loop.run_until_complete(
                        manager.broadcast({
                            "event": "THREAT",
                            "source_ecu": message["source_ecu"],
                            "threat_type": threat,
                            "severity": "HIGH"
                        })
                    )

                    loop.close()

                except:
                    pass

            # Create Incident
                incident = IncidentLog(
    incident_name=threat,
    severity="HIGH",
    status="OPEN",
    assigned_to="SOC Analyst"
)

            db.add(incident)
        # alert = create_alert(threat)

        # alert_log = AlertLog(
        #     timestamp=alert["timestamp"],
        #     alert_name=alert["alert_name"],
        #     severity=alert["severity"],
        #     status=alert["status"]
        # )

        # db.add(alert_log)
    db.commit()
    db.close()

    return data

@app.get("/live/can")
def live_can():

    db = SessionLocal()

    messages = (
        db.query(CANLog)
        .order_by(CANLog.id.desc())
        .limit(10)
        .all()
    )

    db.close()

    return [
        {
            "id": m.id,
            "source_ecu": m.source_ecu,
            "can_id": m.can_id,
            "message_type": m.message_type,
            "value": m.value
        }
        for m in messages
    ]

@app.get("/live/threats")
def live_threats():

    db = SessionLocal()

    threats = (
        db.query(ThreatLog)
        .order_by(ThreatLog.id.desc())
        .limit(10)
        .all()
    )

    db.close()

    return [
        {
            "id": t.id,
            "source_ecu": t.source_ecu,
            "can_id": t.can_id,
            "threat_type": t.threat_type,
            "severity": t.severity
        }
        for t in threats
    ]

@app.get("/live/stats")
def live_stats():

    db = SessionLocal()

    total_can = db.query(CANLog).count()
    total_threats = db.query(ThreatLog).count()

    db.close()

    return {
        "total_can": total_can,
        "total_threats": total_threats,
        "ecus_active": 4
    }

@app.get("/live/risk")
def live_risk():

    db = SessionLocal()

    threats = db.query(ThreatLog).all()

    result = {
        "Engine ECU": 0,
        "Brake ECU": 0,
        "Infotainment ECU": 0,
        "Gateway ECU": 0
    }

    for threat in threats:

        if threat.source_ecu in result:
            result[threat.source_ecu] += 1

    db.close()

    return result

@app.get("/simulate-attack")
def simulate_attack():

    attack = generate_attack()

    return attack

@app.get("/risk-score")
def risk_score():

    db = SessionLocal()

    threats = db.query(ThreatLog).count()

    score = calculate_risk(threats)

    db.close()

    return {
        "total_threats": threats,
        "risk_level": score
    }

@app.get("/threat-intel")
def threat_intel():

    return THREAT_DB

@app.get("/alerts")
def get_alerts():

    db = SessionLocal()

    alerts = (
        db.query(AlertLog)
        .order_by(AlertLog.id.desc())
        .limit(20)
        .all()
    )

    result = []

    for a in alerts:

        result.append({
            "id": a.id,
            "timestamp": a.timestamp,
            "alert_name": a.alert_name,
            "severity": a.severity,
            "status": a.status
        })

    db.close()

    return result

# @app.get("/incidents")
# def get_incidents():

#     db = SessionLocal()

#     incidents = (
#         db.query(IncidentLog)
#         .order_by(IncidentLog.id.desc())
#         .all()
#     )

#     result = []

#     for i in incidents:

#         result.append({
#             "id": i.id,
#             "threat_type": i.threat_type,
#             "severity": i.severity,
#             "response_action": i.response_action,
#             "status": i.status
#         })

#     db.close()

#     return result