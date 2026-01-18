#blink detector1.0 working
import cv2
import dlib
import numpy as np
from scipy.spatial import distance

# Load dlib's face detector and facial landmarks predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(r"C:\Users\LOQ\Documents\code\FLD\shape_predictor_68_face_landmarks.dat")
uio=0
def eye_aspect_ratio(eye):
    # Compute the eye aspect ratio (EAR)
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    ear = (A + B) / (2.0 * C)
    return ear

# Load the webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = detector(gray)
    
    for face in faces:
        landmarks = predictor(gray, face)
        
        # Get the coordinates for the left and right eyes
        left_eye = []
        right_eye = []
        
        for n in range(36, 42):
            left_eye.append((landmarks.part(n).x, landmarks.part(n).y))
        for n in range(42, 48):
            right_eye.append((landmarks.part(n).x, landmarks.part(n).y))
        
        left_eye = np.array(left_eye)
        right_eye = np.array(right_eye)
        
        # Compute the eye aspect ratio for both eyes
        left_ear = eye_aspect_ratio(left_eye)
        right_ear = eye_aspect_ratio(right_eye)
        
        # Average the two eye aspect ratios
        ear = (left_ear + right_ear) / 2.0
        
        # Check if the EAR is below a certain threshold to indicate blink
        if ear < 0.3 :
            cv2.putText(frame, "Blinking", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            uio+=1
        
    # Display the result
    cv2.imshow("Face Liveness Detection", frame)
    
    # Exit the loop when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print(uio)
        break

cap.release()
cv2.destroyAllWindows()
