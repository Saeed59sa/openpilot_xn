"""
BYD starter values — strictly from the provided log (no guesses).

Facts from log:
- Device type: tizi (Comma 3/3X)   [oai_citation:4‡Logs_BYD_HAN_HC.pdf](file-service://file-1uMRuLcjUdR5YA97yscrTS)
- openpilot version/branch: 0.10.0 / release3   [oai_citation:5‡Logs_BYD_HAN_HC.pdf](file-service://file-1uMRuLcjUdR5YA97yscrTS)
- CAN-FD enabled on bus0 & bus2, 500/2000 kbps, BRS enabled   [oai_citation:6‡Logs_BYD_HAN_HC.pdf](file-service://file-1uMRuLcjUdR5YA97yscrTS)
- Repeating CAN frames on bus0 and bus2 for many addresses (see list below)   [oai_citation:7‡Logs_BYD_HAN_HC.pdf](file-service://file-1uMRuLcjUdR5YA97yscrTS)

Unknown (not in log): mass, wheelbase, steerRatio, torque limits, DBC specifics.
We leave placeholders = 0.0 and DO NOT send outputs (safety=noOutput).
"""

from dataclasses import dataclass

class CAR:
  BYD_HAN_EV_HC = "BYD HAN EV (HC)"

@dataclass
class PlatformConfig:
  # Confirmed by log: CAN-FD active on bus0 & bus2
  CANFD: bool = True
  # DBC filename is unknown from the log; keep a generic placeholder string.
  dbc: str = "byd_canfd"

# Addresses observed on both bus0 and bus2 in the log (for reference only):
OBSERVED_CAN_IDS = [
  0x213, 0x287, 0x289, 0x291, 0x311, 0x496, 0x536, 0x544, 0x546, 0x547,
  0x668, 0x790, 0x801, 0x802, 0x814, 0x815, 0x834, 0x860, 0x879, 0x884,
  0x944, 0x1040, 0x1058, 0x1092, 0x1322
]

def get_platform_config(name: str) -> PlatformConfig:
  if name == CAR.BYD_HAN_EV_HC:
    return PlatformConfig()
  raise KeyError(f"Unknown car: {name}")
