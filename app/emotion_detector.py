# app/emotion_detector.py
import os
from pathlib import Path

# Ensure DEEPFACE_HOME is set to a writable directory
if "DEEPFACE_HOME" not in os.environ:
    try:
        home_dir = Path.home() / ".deepface"
        home_dir.mkdir(parents=True, exist_ok=True)
        os.environ["DEEPFACE_HOME"] = str(Path.home())
    except (PermissionError, OSError):
        local_dir = Path(__file__).resolve().parent.parent / ".deepface"
        local_dir.mkdir(parents=True, exist_ok=True)
        os.environ["DEEPFACE_HOME"] = str(local_dir)

from deepface import DeepFace
import cv2

def detect_emotion_from_frame(frame):
    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        return result[0]['dominant_emotion'].capitalize()
    except Exception as e:
        print(f"Error detecting emotion: {e}")
        return "Neutral"
