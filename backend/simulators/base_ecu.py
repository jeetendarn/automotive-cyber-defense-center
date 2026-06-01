from datetime import datetime


class BaseECU:
    def __init__(self, ecu_name, can_id):
        self.ecu_name = ecu_name
        self.can_id = can_id
        self.status = "ACTIVE"

    def generate_message(self):
        return {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "can_id": self.can_id,
            "source_ecu": self.ecu_name,
            "message_type": "generic",
            "value": "N/A"
        }