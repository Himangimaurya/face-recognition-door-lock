import sys
import os
import cv2
import streamlit as st

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from src.camera import Camera
from src.face_encoder import FaceEncoder
from src.face_recognizer import FaceRecognizer
from src.lock_controller import LockController
from src.utils import log_access

# -------------------- CONFIG --------------------
KNOWN_FACES_DIR = "data/known_faces"
LOG_FILE = "data/logs/access.log"

os.makedirs(KNOWN_FACES_DIR, exist_ok=True)
os.makedirs("data/logs", exist_ok=True)

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="AI Door Lock",
    layout="wide",
    page_icon="🔐"
)

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
body { background-color: #0f172a; }
.main { background-color: #0f172a; color: #e5e7eb; }
h1, h2, h3 { color: #e5e7eb; }

.sidebar .sidebar-content { background-color: #020617; }

.stButton > button {
    border-radius: 10px;
    background: linear-gradient(90deg, #6366f1, #22c55e);
    color: white;
    font-weight: bold;
    border: none;
    padding: 0.6em 1.4em;
}

.status-box {
    border-radius: 12px;
    padding: 1rem;
    margin-top: 1rem;
    font-size: 1.2rem;
    font-weight: bold;
    text-align: center;
}

.granted { background: #16a34a; color: white; }
.denied  { background: #dc2626; color: white; }
.idle    { background: #334155; color: white; }

.log-box {
    background: #020617;
    padding: 1rem;
    border-radius: 10px;
    height: 350px;
    overflow-y: auto;
    color: #e5e7eb;
    font-family: monospace;
}

.footer {
    text-align: center;
    color: #94a3b8;
    margin-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown("## 🔐 AI Face Recognition Door Lock System")
st.caption("Real-time smart door access control using computer vision")

# -------------------- LOAD SYSTEM --------------------
@st.cache_resource
def load_system():
    encoder = FaceEncoder()
    recognizer_model, label_map = encoder.load_and_encode_faces()

    if recognizer_model is None:
        return None, None, None, None

    recognizer = FaceRecognizer(recognizer_model, label_map)
    lock = LockController()
    camera = Camera()
    return recognizer, lock, camera, label_map

recognizer, lock, camera, label_map = load_system()

# -------------------- SIDEBAR --------------------
menu = st.sidebar.selectbox(
    "📂 Menu",
    ["Live Access", "Register User", "Manage Users", "View Logs"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**System Info**")
if label_map:
    st.sidebar.write("👤 Registered Users:", ", ".join(label_map.keys()))
else:
    st.sidebar.write("👤 Registered Users: None")

# -------------------- LIVE ACCESS --------------------
if menu == "Live Access":
    st.subheader("📸 Live Door Access")

    col1, col2 = st.columns(2)
    start = col1.button("▶ Start Camera")
    stop  = col2.button("⏹ Stop Camera")

    frame_placeholder = st.empty()
    status_placeholder = st.empty()

    if "run" not in st.session_state:
        st.session_state["run"] = False

    if start:
        st.session_state["run"] = True

    if stop:
        st.session_state["run"] = False
        if camera:
            camera.release()
        status_placeholder.markdown(
            "<div class='status-box idle'>Camera stopped</div>",
            unsafe_allow_html=True
        )

    while st.session_state["run"] and camera:
        frame = camera.get_frame()
        if frame is None:
            status_placeholder.markdown(
                "<div class='status-box denied'>Camera not detected</div>",
                unsafe_allow_html=True
            )
            break

        results = recognizer.recognize_faces(frame)

        if results:
            for name, is_known in results:
                if is_known:
                    status_placeholder.markdown(
                        f"<div class='status-box granted'>ACCESS GRANTED: {name}</div>",
                        unsafe_allow_html=True
                    )
                    log_access(f"ACCESS GRANTED - {name}")
                    lock.unlock()
                else:
                    status_placeholder.markdown(
                        "<div class='status-box denied'>ACCESS DENIED</div>",
                        unsafe_allow_html=True
                    )
                    log_access("ACCESS DENIED - Unknown Face")
                    lock.deny()
        else:
            status_placeholder.markdown(
                "<div class='status-box idle'>Waiting for face...</div>",
                unsafe_allow_html=True
            )

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(frame, channels="RGB")

        if not st.session_state["run"]:
            break

# -------------------- REGISTER USER --------------------
elif menu == "Register User":
    st.subheader("📥 Register New User")

    name = st.text_input("Enter Username")
    capture_btn = st.button("📸 Capture Face")

    frame_placeholder = st.empty()
    status_placeholder = st.empty()

    if "reg_cam" not in st.session_state:
        st.session_state["reg_cam"] = False

    if capture_btn:
        st.session_state["reg_cam"] = True

    if st.session_state["reg_cam"] and name:
        if not camera:
            camera = Camera()

        frame = camera.get_frame()
        if frame is not None:
            frame_placeholder.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

            file_path = os.path.join(KNOWN_FACES_DIR, f"{name}.jpg")
            cv2.imwrite(file_path, frame)

            status_placeholder.success(f"User '{name}' registered successfully!")
            st.session_state["reg_cam"] = False
            st.cache_resource.clear()
        else:
            status_placeholder.error("Camera not detected")

# -------------------- MANAGE USERS --------------------
elif menu == "Manage Users":
    st.subheader("👥 Manage Users")

    users = [f for f in os.listdir(KNOWN_FACES_DIR) if f.lower().endswith(".jpg")]

    if users:
        selected = st.selectbox("Select User", users)

        if st.button("❌ Delete User"):
            os.remove(os.path.join(KNOWN_FACES_DIR, selected))
            st.success(f"Deleted {selected}")
            st.cache_resource.clear()
    else:
        st.info("No users found")

# -------------------- VIEW LOGS --------------------
elif menu == "View Logs":
    st.subheader("📜 Access Logs")

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            logs = f.read().strip()

        if logs:
            st.markdown(
                f"<div class='log-box'>{logs.replace(chr(10), '<br>')}</div>",
                unsafe_allow_html=True
            )
        else:
            st.info("No logs yet.")
    else:
        st.info("Log file not found.")

# -------------------- FOOTER --------------------
st.markdown("""
<div class="footer">
    🚀 AI Door Lock System | Python + OpenCV | Modular Architecture  
</div>
""", unsafe_allow_html=True)
