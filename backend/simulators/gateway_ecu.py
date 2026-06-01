from simulators.base_ecu import BaseECU


class GatewayECU(BaseECU):

    def __init__(self):
        super().__init__("Gateway ECU", "0x104")

    def generate_message(self):
        return {
            "source_ecu": self.ecu_name,
            "can_id": self.can_id,
            "message_type": "network_status",
            "value": "HEALTHY"
        }