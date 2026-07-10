from ultralytics import YOLO

model = YOLO("models/fire.pt")

print(model.names)