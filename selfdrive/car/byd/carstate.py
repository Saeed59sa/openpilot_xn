"""
Minimal CarState — we will NOT guess signals.
All values are placeholders until signals are identified from DBC/route.
"""

from cereal import car
from openpilot.selfdrive.car.interfaces import CarStateBase

class CarState(CarStateBase):
  def __init__(self, CP):
    super().__init__(CP)

  def update(self, cp, cp_cam=None):
    ret = car.CarState.new_message()

    # Placeholders only (no guesses for signals)
    ret.vEgo = 0.0
    ret.steeringAngleDeg = 0.0
    ret.steeringPressed = False
    ret.brakePressed = False
    ret.gasPressed = False
    ret.gearShifter = car.CarState.GearShifter.park
    ret.doorOpen = False
    ret.seatbeltUnlatched = False

    return ret
