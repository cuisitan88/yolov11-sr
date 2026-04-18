from ultralytics import YOLO
model = YOLO('yolo26-fsrm.yaml')
print(model.model) 