"""
Smart Glasses - Object + Text Recognition with Speech (Mac Demo)
Run with your Mac's webcam. Requires Homebrew-installed Tesseract.
"""

import cv2
import numpy as np
import pytesseract
import pyttsx3
import os

# --- Setup Tesseract Path (Mac Brew default) ---
pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

# --- Setup Text-to-Speech ---
engine = pyttsx3.init()
engine.setProperty("rate", 170)   # Speed of speech
engine.setProperty("volume", 1.0)

def speak(text):
    """Speak detected text/object"""
    print("[SPEAKING]:", text)
    engine.say(text)
    engine.runAndWait()

# --- Load Object Detection Model ---
PROTOTXT = "models/MobileNetSSD_deploy.prototxt.txt"
MODEL = "models/MobileNetSSD_deploy.caffemodel"

if not os.path.exists(PROTOTXT) or not os.path.exists(MODEL):
    raise FileNotFoundError("Model files not found. Place them in models/ folder.")

net = cv2.dnn.readNetFromCaffe(PROTOTXT, MODEL)

# Classes the model can detect
CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
           "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
           "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
           "sofa", "train", "tvmonitor"]

# --- Start Webcam ---
cap = cv2.VideoCapture(0)  # Mac default camera is index 0
if not cap.isOpened():
    raise Exception("Could not open webcam. Try another index (1, 2).")

print("[INFO] Smart Glasses running... Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    (h, w) = frame.shape[:2]

    # --- Object Detection ---
    blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)),
                                 0.007843, (300, 300), 127.5)
    net.setInput(blob)
    detections = net.forward()

    detected_objects = []

    for i in range(detections.shape[2]):
        confidence = detections[0, 0, i, 2]

        if confidence > 0.5:
            idx = int(detections[0, 0, i, 1])
            label = CLASSES[idx]
            detected_objects.append(label)

            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            (startX, startY, endX, endY) = box.astype("int")

            cv2.rectangle(frame, (startX, startY), (endX, endY),
                          (0, 255, 0), 2)
            cv2.putText(frame, label, (startX, startY - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # --- OCR Text Recognition ---
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)

    if text.strip():
        cv2.putText(frame, f"Text: {text.strip()[:30]}...",
                    (10, h - 20), cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (0, 0, 255), 2)

    # --- Speak Results ---
    if detected_objects:
        speak("Detected: " + ", ".join(set(detected_objects)))
    elif text.strip():
        speak("Text reads: " + text.strip())

    # --- Show Video Feed ---
    cv2.imshow("Smart Glasses (Mac Demo)", frame)

    # Quit with "q"
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
