import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Camera settings
CAMERA_INDEX = 0

# Face recognition threshold
MATCH_THRESHOLD = 0.45

# Folder paths
KNOWN_FACES_DIR = os.path.join(BASE_DIR, "data", "known_faces")
LOG_DIR = os.path.join(BASE_DIR, "data", "logs")
LOG_FILE = os.path.join(LOG_DIR, "access.log")

# Ensure log directory exists
os.makedirs(LOG_DIR, exist_ok=True)
