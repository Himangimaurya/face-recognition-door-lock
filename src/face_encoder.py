import cv2
import os
import numpy as np
from config import KNOWN_FACES_DIR

class FaceEncoder:
    def __init__(self):
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()

    def load_and_encode_faces(self):
        faces = []
        labels = []
        label_map = {}
        current_label = 0

        if not os.path.exists(KNOWN_FACES_DIR):
            os.makedirs(KNOWN_FACES_DIR)

        for file in os.listdir(KNOWN_FACES_DIR):
            if file.lower().endswith((".jpg", ".png", ".jpeg")):
                path = os.path.join(KNOWN_FACES_DIR, file)
                name = os.path.splitext(file)[0]

                img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
                if img is None:
                    print(f"⚠️ Skipped unreadable file: {file}")
                    continue

                img = cv2.resize(img, (200, 200))
                faces.append(img)

                if name not in label_map:
                    label_map[name] = current_label
                    current_label += 1

                labels.append(label_map[name])

        if len(faces) == 0:
            print("❌ ERROR: No valid face images found in data/known_faces/")
            print("👉 Add at least ONE clear face image and restart.")
            return None, None

        self.recognizer.train(faces, np.array(labels))
        print(f"✅ Trained on {len(faces)} face(s)")

        return self.recognizer, label_map


