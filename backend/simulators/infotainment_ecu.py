import random
from simulators.base_ecu import BaseECU


class InfotainmentECU(BaseECU):

    def __init__(self):
        super().__init__("Infotainment ECU", "0x103")

    def generate_message(self):
        return {
            "source_ecu": self.ecu_name,
            "can_id": self.can_id,
            "message_type": "volume",
            "value": random.randint(0, 100)
        }