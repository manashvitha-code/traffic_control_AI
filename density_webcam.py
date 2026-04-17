import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_density(direction):

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    max_vehicle_count = 0

    while True:

        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame, verbose=False)

        vehicle_count = 0

        for r in results:
            for box in r.boxes:

                cls = int(box.cls[0])

                # vehicle classes
                if cls in [2,3,5,7]:

                    vehicle_count += 1

                    x1,y1,x2,y2 = map(int,box.xyxy[0])
                    cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

        max_vehicle_count = max(max_vehicle_count, vehicle_count)

        cv2.putText(frame,
                    f"Direction: {direction}",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,255,0),
                    2)

        cv2.putText(frame,
                    f"Vehicles detected: {vehicle_count}",
                    (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,255),
                    2)

        cv2.putText(frame,
                    "Press ENTER to save density",
                    (20,120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0,255,0),
                    2)

        cv2.imshow("Traffic Density Detection", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == 13:
            break

    cap.release()
    cv2.destroyAllWindows()

    vehicles = max_vehicle_count

    # 5% density scaling
    density = min(vehicles * 5, 100)

    print(direction, "density saved")

    return density