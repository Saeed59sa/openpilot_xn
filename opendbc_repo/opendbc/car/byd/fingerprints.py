"""
FW-based fingerprints for BYD.
NOTE: The provided log snippet does not contain explicit FW byte strings (EPS/camera/radar).
Do not add guessed values. Fill these entries only when FW bytes are extracted from a route.
"""

from opendbc.car.structs import CarParams
Ecu = CarParams.Ecu

FW_VERSIONS = {
  # Use the same string as in selfdrive/car/byd/values.py
  "BYD HAN EV (HC)": {
    # (Ecu.eps, 0x7d4, None): [b'...'],      # Fill ONLY with real bytes from your FW dump
    # (Ecu.fwdCamera, 0x7c4, None): [b'...'],
    # (Ecu.fwdRadar, 0x7d0, None): [b'...'],
  },
}
