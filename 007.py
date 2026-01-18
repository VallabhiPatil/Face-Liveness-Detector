#all integrated 1.0

import cv2
import dlib
import random
import speech_recognition as sr

detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(r"C:\Users\LOQ\Documents\code\FLD\shape_predictor_68_face_landmarks.dat")
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")

def detect_head_tilt(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    for face in faces:
        landmarks = predictor(gray, face)
        nose = landmarks.part(30).x
        chin = landmarks.part(8).x
        if abs(nose - chin) > 10:
            return True  # Head tilt detected
    return False

def detect_smile(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    smiles = smile_cascade.detectMultiScale(gray, scaleFactor=1.8, minNeighbors=20)
    return len(smiles) > 0

def speech_verification():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say the word: 'hello'")
        audio = recognizer.listen(source, timeout=5)
    try:
        text = recognizer.recognize_google(audio)
        return "hello   " in text.lower()
    except:
        return False

if __name__ == "__main__":
    cap = cv2.VideoCapture(0)
    _, frame = cap.read()
    
    challenge = random.choice(["head", "smile", "speech"])
    print(f"Perform this action: {challenge}")

    if challenge == "head":
        while not detect_head_tilt(frame):
            _, frame = cap.read()
    elif challenge == "smile":
        while not detect_smile(frame):
            _, frame = cap.read()
    elif challenge == "speech":
        while not speech_verification():
            print("Try again!")

    print("Challenge completed!")
    cap.release()
    cv2.destroyAllWindows()
