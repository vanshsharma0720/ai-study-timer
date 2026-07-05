AI Study Timer with Emotion Detection

A Python-based study timer that uses a webcam to detect facial emotions periodically and tracks emotional trends over a study session. At the end of the session, it generates a simple visualization of emotional states over time.

Features:
25-minute focused study timer
Emotion detection every 15 seconds using a webcam
Tracks emotional state over time
Displays a summary chart at the end of session

Requirements:
Python 3.10+
Webcam

Setup:
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt

Run:
python study_timer.py

Notes:
Make sure your webcam is enabled and accessible before running the program.
