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

        models_dir = os.path.join(ROOT_DIR, "models")
        models_list = []
        if os.path.exists(models_dir):
            for f in os.listdir(models_dir):
                if f.endswith(".pt"):
                    name = os.path.splitext(f)[0].replace("_", " ").title() + " Detector"
                    models_list.append(name)

        if not models_list:
            models_list = ["Weapon Detector", "Fire Detector"]

        return {
            "status": "online",
            "device": config.DEVICE,
            "gpu": gpu_name,
            "database": database_status,
            "camera_count": 1,
            "models": models_list
        }