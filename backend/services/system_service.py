import os
import sys
import sqlite3
import torch

# Add project root to Python path
ROOT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import config


class SystemService:

    def __init__(self):

        self.database = os.path.join(ROOT_DIR, "events.db")

    def get_status(self):

        database_status = "Disconnected"

        try:

            conn = sqlite3.connect(self.database)

            conn.close()

            database_status = "Connected"

        except:

            pass

        gpu_name = "CPU"

        if torch.cuda.is_available():

            gpu_name = torch.cuda.get_device_name(0)

        return {

            "status": "online",

            "device": config.DEVICE,

            "gpu": gpu_name,

            "database": database_status,

            "camera_count": 1,

            "models": [

                "Weapon Detector",

                "Fire Detector"

            ]

        }