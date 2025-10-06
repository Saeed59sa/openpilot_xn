"""
CarController — disabled outputs (noOutput behavior).
We will keep it empty until we have verified CAN command frames.
"""

from cereal import car
from openpilot.selfdrive.car.interfaces import CarControllerBase

class CarController(CarControllerBase):
  def __init__(self, dbc_name, CP, VM):
    super().__init__(dbc_name, CP, VM)

  def update(self, CC, CS, now_nanos):
    # No CAN messages returned -> no outputs
    actuators = car.CarControl.Actuators.new_message()
    actuators.steer = 0.0
    actuators.gas = 0.0
    actuators.brake = 0.0
    return actuators, []
