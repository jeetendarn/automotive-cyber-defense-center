import random
from simulators.base_ecu import BaseECU


class EngineECU(BaseECU):

    def __init__(self):
        super().__init__("Engine ECU", "0x101")

    def generate_message(self):
        return {
            "source_ecu": self.ecu_name,
            "can_id": self.can_id,
            "message_type": "speed",
            "value": random.randint(40, 120)
        }