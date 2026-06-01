from simulators.engine_ecu import EngineECU
from simulators.brake_ecu import BrakeECU
from simulators.infotainment_ecu import InfotainmentECU
from simulators.gateway_ecu import GatewayECU


class Vehicle:

    def __init__(self):

        self.ecus = [
            EngineECU(),
            BrakeECU(),
            InfotainmentECU(),
            GatewayECU()
        ]

    def get_can_messages(self):

        messages = []

        for ecu in self.ecus:
            messages.append(ecu.generate_message())

        return messages