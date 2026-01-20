import cv2

import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from src.camera import Camera
from src.face_encoder import FaceEncoder
from src.face_recognizer import FaceRecognizer
from src.lock_controller import LockController
from src.utils import log_access

def main():
    print("Loading known faces...")
    encoder = FaceEncoder()
    recognizer_model, label_map = encoder.load_and_encode_faces()

    if recognizer_model is None:
        print("❌ System stopped: No faces to recognize.")
        return

    recognizer = FaceRecognizer(recognizer_model, label_map)
    lock = LockController()
    camera = Camera()

    print("Starting AI Face Lock System...")

    while True:
        frame = camera.get_frame()
        if frame is None:
            print("❌ Camera not detected")
            break

        results = recognizer.recognize_faces(frame)

        if not results:
            cv2.imshow("AI Face Lock", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
            continue

        for name, is_known in results:
            if is_known:
                print("Access Granted:", name)
                log_access(f"ACCESS GRANTED - {name}")
                lock.unlock()
            else:
                print("Access Denied")
                log_access("ACCESS DENIED - Unknown Face")
                lock.deny()

        cv2.imshow("AI Face Lock", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
