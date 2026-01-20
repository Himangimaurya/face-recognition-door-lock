import cv2
import os
from config import KNOWN_FACES_DIR

class UserManager:
    def __init__(self):
        os.makedirs(KNOWN_FACES_DIR, exist_ok=True)

    def register_user(self, username, camera):
        print("Capturing face... Please look at the camera.")

        frame = camera.get_frame()
        if frame is None:
            print("Camera error")
            return False

        file_path = os.path.join(KNOWN_FACES_DIR, f"{username}.jpg")
        cv2.imwrite(file_path, frame)

        print(f"User '{username}' registered successfully.")
        return True

    def list_users(self):
        return [f for f in os.listdir(KNOWN_FACES_DIR) if f.endswith(".jpg")]

    def delete_user(self, username):
        file_path = os.path.join(KNOWN_FACES_DIR, f"{username}.jpg")
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False
