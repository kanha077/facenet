import os
import cv2
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def enroll_student(name):

    folder = os.path.join(BASE_DIR, "data", "faces", name)

    os.makedirs(folder,exist_ok=True)

    cap = cv2.VideoCapture(0)

    count = 0
    time.sleep(1) # wait for camera to warm up

    while count < 20:

        ret,frame = cap.read()
        if not ret:
            break

        cv2.imshow("Enrollment",frame)
        cv2.waitKey(1) # Updates the window

        path = os.path.join(folder,f"{count}.jpg")

        cv2.imwrite(path,frame)

        count += 1
        time.sleep(0.1) # Delay between frames

    cap.release()
    cv2.destroyAllWindows()