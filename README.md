# AI-Based Face Recognition Door Lock System

## Overview
This project uses Python and Computer Vision to simulate a smart door lock system.
It recognizes faces using a webcam and unlocks the door for authorized users.

## Features
- Face recognition using webcam
- Known face encoding
- Simulated door lock
- Logging of unknown access attempts
- Modular, beginner-friendly design

## Setup Steps
1. Install Python 3.8+
2. Install dependencies:
   pip install -r requirements.txt

3. Add user face images to:
   data/known_faces/

4. Run the project:
   python main.py

## Run Instructions
- Press "q" to exit.
- Console shows access status.
- Logs saved to:
  data/logs/access.log

## Add Users Guide
1. Capture a clear face photo.
2. Save it in:
   data/known_faces/
3. Rename file as:
   your_name.jpg
4. Restart the system.

## Technologies Used
- Python
- OpenCV
- face_recognition
- NumPy
- Webcam
