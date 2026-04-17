import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def pedestrian_crossing():

    mode = input("Pedestrian detection mode (1-Webcam / 2-Manual): ")

    # ----------------------------
    # MANUAL PEDESTRIAN INPUT
    # ----------------------------
    if mode == "2":

        ans = input("Is pedestrian crossing? (Y/N): ")

        if ans.upper() == "Y":
            return True
        else:
            return False


    # ----------------------------
    # WEBCAM PEDESTRIAN DETECTION
    # ----------------------------
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

    person_found = False

    while True:

        ret, frame = cap.read()
        if not ret:
            break

        # disable YOLO console logs
        results = model(frame, verbose=False)

        for r in results:
            for box in r.boxes:

                cls = int(box.cls[0])

                if cls == 0:   # person class

                    person_found = True

                    x1,y1,x2,y2 = map(int,box.xyxy[0])
                    cv2.rectangle(frame,(x1,y1),(x2,y2),(255,0,0),2)

        cv2.putText(frame,
                    "Pedestrian Detection",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,255,0),
                    2)

        cv2.putText(frame,
                    "Press ENTER to confirm",
                    (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0,255,0),
                    2)

        cv2.imshow("Pedestrian Detection", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == 13:   # ENTER
            break

    cap.release()
    cv2.destroyAllWindows()

    return person_found