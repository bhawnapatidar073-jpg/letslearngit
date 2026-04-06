# REAL-TIME OBJECT DETECTION WITH YOLOv8 (CPU Only

import os
# FORCE PyTorch to use CPU (Fixes WinError 1114)
os.environ['FORCE_CUDA'] = '0'
os.environ['CUDA_VISIBLE_DEVICES'] = ''


# IMPORT LIBRARIES

from ultralytics import YOLO
import cv2


# LOAD YOLOv8 MODEL

# yolov8n.pt = small model for fast real-time detection
model = YOLO('yolov8n.pt')

# CHOOSE OBJECT TO DETECt
TARGET_OBJECT = "person"  # Change this to "car", "dog", "cat", etc.


# START WEBCAM

cap = cv2.VideoCapture(0)  # 0 = default webcam

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # RUN DETECTION
    results = model(frame)

    # COPY FRAME TO DRAW
    annotated_frame = frame.copy()

    # LOOP THROUGH DETECTIONS
    for result in results:
        boxes = result.boxes
        for box in boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]

            # ONLY SHOW TARGET OBJECT
            if label == TARGET_OBJECT:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(annotated_frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    # DISPLAY FRAME
    cv2.imshow(f"YOLOv8 - Detecting {TARGET_OBJECT}", annotated_frame)

    # PRESS 'Q' TO QUIT
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# RELEASE WEBCAM AND CLOSE WINDOWS
cap.release()
cv2.destroyAllWindows()