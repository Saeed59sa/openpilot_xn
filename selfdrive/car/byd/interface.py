"""
BYD Interface — strictly log-backed setup.
- Sets canFd=True (confirmed by log)
- Sets safetyModel=noOutput (no actuator commands)
- Does NOT set mass/wheelbase/steerRatio because they're not present in the log
"""

from cereal import car
from openpilot.selfdrive.car.interfaces import CarInterfaceBase
from .values import CAR, get_platform_config

class CarInterface(CarInterfaceBase):
  @staticmethod
  def get_params(candidate, fingerprint=None, car_fw=None, disable_openpilot_long=False):
    ret = car.CarParams.new_message()
    ret.carName = "byd"
    ret.carFingerprint = candidate

    cfg = get_platform_config(candidate)
    ret.canFd = bool(cfg.CANFD)

    # Disable all outputs (safety)
    ret.safetyConfigs = [{
      "safetyModel": car.CarParams.SafetyModel.noOutput,
      "safetyParam": 0,
    }]

    # We intentionally DO NOT set mass/wheelbase/steerRatio since the log does not provide them.
    # Placeholders (kept as 0.0) are acceptable for noOutput mode, until real values are provided.
    ret.mass = 0.0
    ret.wheelbase = 0.0
    ret.steerRatio = 0.0
    ret.tireStiffnessFactor = 0.0

    # keep longitudinal disabled
    ret.openpilotLongitudinalControl = False

    return ret

  @staticmethod
  def init(CP, logcan, sendcan):
    return
