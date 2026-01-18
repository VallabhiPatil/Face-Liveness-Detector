#reflection detection without screen light

import cv2
import numpy as np
import dlib

# Load face detector and predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(r"C:\Users\LOQ\Documents\code\FLD\shape_predictor_68_face_landmarks.dat")

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = detector(gray)

    for face in faces:
        landmarks = predictor(gray, face)
        
        # Extract points for the nose or eyes (for reflection analysis)
        nose = (landmarks.part(30).x, landmarks.part(30).y)
        left_eye = (landmarks.part(36).x, landmarks.part(36).y)
        right_eye = (landmarks.part(45).x, landmarks.part(45).y)

        # You can use these points to analyze the face's reflection by checking pixel intensities
        # For simplicity, let's check the brightness level in the region of the eyes and nose
        eye_region = frame[min(left_eye[1], right_eye[1]):max(left_eye[1], right_eye[1]),
                           min(left_eye[0], right_eye[0]):max(left_eye[0], right_eye[0])]
        
        # Check the brightness of the eye region
        brightness = np.mean(eye_region)
        
        # Analyze if the brightness is consistent (live face will have varied brightness)
        if brightness > 110:  # Adjust threshold based on the screen brightness and your needs
            cv2.putText(frame, "Reflection Detected: Live", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Potential Spoof: Reflection Abnormal", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Show the frame
    cv2.imshow("Reflection Analysis", frame)

    # Exit the loop when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
