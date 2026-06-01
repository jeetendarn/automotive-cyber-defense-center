from database.db import SessionLocal
from database.models import CANLog


def save_can_messages(messages):

    db = SessionLocal()

    try:

        for msg in messages:

            log = CANLog(
                source_ecu=msg["source_ecu"],
                can_id=msg["can_id"],
                message_type=msg["message_type"],
                value=str(msg["value"])
            )

            db.add(log)

        db.commit()

    finally:
        db.close()