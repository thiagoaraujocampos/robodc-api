import os
from enum import Enum

class ROSVersion(str, Enum):
    ROS1 = "ros1"
    ROS2 = "ros2"

class Settings:
    APP_NAME: str = "RoboDC API"
    VERSION: str = "2.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    ROS_VERSION: ROSVersion = ROSVersion(os.getenv("ROS_VERSION", "ros1"))
    ROS_NODE_NAME: str = os.getenv("ROS_NODE_NAME", "robodc_api_node")
    
    BLUETOOTH_ADDRESS: str = os.getenv("BLUETOOTH_ADDRESS", "8C:AA:B5:93:69:EE")
    BLUETOOTH_PORT: int = int(os.getenv("BLUETOOTH_PORT", "1"))
    
    CORS_ORIGINS: list = ["*"]

settings = Settings()

AVAILABLE_LOCATIONS = {
    "LE-1": (-37.99, -5.45, 1.0, 0.0),
    "LE-2": (-30.15, -5.03, 1.0, 0.0),
    "LE-3": (-22.68, -4.45, 1.0, 0.0),
    "LE-4": (-15.36, -4.11, 1.0, 0.0),
    "Suporte": (-11.30, -3.92, 1.0, 0.0),
    "PPG-CC4": (-2.54, -3.12, 1.0, 0.0),
    "Maker": (7.46, -2.39, 1.0, 0.0),
    "LE-5": (9.75, -2.36, 1.0, 0.0),
    "Auditorio": (15.37, -1.86, 1.0, 0.0),
    "Banheiros": (-38.74, -10.59, 1.0, 0.0),
    "Copa": (-38.43, -16.47, 1.0, 0.0),
    "Lig": (-38.01, -22.61, 1.0, 0.0),
    "Reunioes": (-15.52, -23.80, 1.0, 0.0),
    "Chefia": (-12.49, -23.54, 1.0, 0.0),
    "Graduacao": (-18.67, -24.17, 1.0, 0.0),
    "Recepcao": (-12.49, -23.54, 1.0, 0.0),
    "Home": (-1.65, -21.18, 1.0, 0.0)
}

LED_EXPRESSIONS = {
    9: "face happy",
    17: "face sad",
    10: "eyes neutral",
    18: "eyes closed",
    26: "eyes partially_closed ",
    34: "eyes partially_open",
    42: "eyes slight_left",
    50: "eyes left",
    58: "eyes realleft",
    66: "eyes slight_right",
    74: "eyes right",
    82: "eyes real_right",
    11: "left eye neutral",
    19: "left eye closed",
    27: "left eye partially_closed",
    35: "left eye partially_open",
    43: "left eye slight_left",
    51: "left eye left",
    59: "left eye realleft",
    67: "left eye slight_right",
    75: "left eye right",
    83: "left eye real_right",
    12: "right eye neutral",
    20: "right eye closed",
    28: "right eye partially_closed",
    36: "right eye partially_open",
    44: "right eye slight_left",
    52: "right eye left",
    60: "right eye realleft",
    68: "right eye slight_right",
    76: "right eye right",
    84: "right eye real_right",
    13: "mouth happy",
    21: "mouth sad",
    29: "mouth partially_open",
    37: "mouth neutral",
    45: "mouth opened",
}
