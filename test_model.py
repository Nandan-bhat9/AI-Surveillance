from ultralytics import YOLO
import config
import os

print("Path:", config.MODEL_PATH)
print("Exists:", os.path.exists(config.MODEL_PATH))

model = YOLO(config.MODEL_PATH)

print("Loaded Successfully!")
print(model.names)