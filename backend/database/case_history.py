from datetime import datetime

CASE_HISTORY = {}

def add_case_event(
    incident_id,
    analyst,
    note
):

    if incident_id not in CASE_HISTORY:

        CASE_HISTORY[incident_id] = []

    CASE_HISTORY[incident_id].append({

        "analyst": analyst,
        "note": note,
        "timestamp": str(datetime.now())

    })