import datetime
from config import LOG_FILE

def get_timestamp():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def log_access(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"[{get_timestamp()}] {message}\n")
