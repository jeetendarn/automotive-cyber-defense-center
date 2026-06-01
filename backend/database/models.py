from database.db import Base
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

class IncidentLog(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True)

    incident_name = Column(String)

    severity = Column(String)

    status = Column(String)

    assigned_to = Column(String)

    priority = Column(
        String,
        default="MEDIUM"
    )

    owner = Column(
        String,
        default="Unassigned"
    )
    
class CANLog(Base):

    __tablename__ = "can_logs"

    id = Column(Integer, primary_key=True, index=True)

    source_ecu = Column(String)

    can_id = Column(String)

    message_type = Column(String)

    value = Column(String)

class ThreatLog(Base):

    __tablename__ = "threat_logs"

    id = Column(Integer, primary_key=True, index=True)

    source_ecu = Column(String)

    can_id = Column(String)

    threat_type = Column(String)

    severity = Column(String)    

class AlertLog(Base):

    __tablename__ = "alert_logs"

    id = Column(Integer, primary_key=True, index=True)

    timestamp = Column(String)

    alert_name = Column(String)

    severity = Column(String)

    status = Column(String)


class CaseNote(Base):

    __tablename__ = "case_notes"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    incident_id = Column(
        Integer
    )

    analyst = Column(
        String
    )

    note = Column(
        String
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )
