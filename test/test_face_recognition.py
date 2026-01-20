import numpy as np
from src.face_recognizer import FaceRecognizer

def test_basic_recognition():
    dummy_encoding = np.zeros((128,))
    known_encodings = np.array([dummy_encoding])
    known_names = ["test_user"]

    recognizer = FaceRecognizer(known_encodings, known_names)
    results = recognizer.recognize_faces(np.zeros((480, 640, 3), dtype=np.uint8))

    assert isinstance(results, list)
