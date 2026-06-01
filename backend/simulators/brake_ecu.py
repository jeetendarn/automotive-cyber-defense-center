import random
from simulators.base_ecu import BaseECU


class BrakeECU(BaseECU):

    def __init__(self):
        super().__init__("Brake ECU", "0x102")

    def generate_message(self):
        return {
            "source_ecu": self.ecu_name,
            "can_id": self.can_id,
            "message_type": "brake_pressure",
            "value": random.randint(10, 90)
        }