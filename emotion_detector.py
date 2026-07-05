
import cv2
from deepface import DeepFace

def detect_emotion():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        return "none"
    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        dominant_emotion = result[0]['dominant_emotion']
    except Exception as e:
        dominant_emotion = "none"
    cap.release()
    cv2.destroyAllWindows()
    return dominant_emotion
