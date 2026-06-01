from simulators.vehicle import Vehicle
from services.can_service import save_can_messages

vehicle = Vehicle()


def generate_can_data():

    messages = vehicle.get_can_messages()

    save_can_messages(messages)

    return messages