import cv2

class FaceRecognizer:
    def __init__(self, recognizer, label_map):
        self.recognizer = recognizer
        self.label_map = {v: k for k, v in label_map.items()}
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

    def recognize_faces(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)

        results = []

        if len(faces) == 0:
            return results

        for (x, y, w, h) in faces:
            face_img = gray[y:y+h, x:x+w]
            face_img = cv2.resize(face_img, (200, 200))

            label, confidence = self.recognizer.predict(face_img)

            if confidence < 80:
                name = self.label_map.get(label, "Unknown")
                results.append((name, True))
            else:
                results.append(("Unknown", False))

        return results

               