import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_emergency(direction):

    cap = cv2.VideoCapture(1)

    emergency = False

    while True:

        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame, verbose=False)

        for r in results:
            for box in r.boxes:

                cls = int(box.cls[0])
                label = model.names[cls]

                # simulate emergency detection
                if label in ["bus","truck"]:

                    emergency = True

                    x1,y1,x2,y2 = map(int,box.xyxy[0])

                    cv2.rectangle(frame,(x1,y1),(x2,y2),(0,0,255),3)

                    cv2.putText(frame,
                                "EMERGENCY VEHICLE",
                                (x1,y1-10),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.8,(0,0,255),2)

        cv2.putText(frame,
                    f"Emergency Check: {direction}",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(255,255,0),2)

        cv2.putText(frame,
                    "Press ENTER to confirm",
                    (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,(0,255,0),2)

        cv2.imshow("Emergency Detection", frame)

        key = cv2.waitKey(1)

        if key == 13:
            break

    cap.release()
    cv2.destroyAllWindows()

    return emergency