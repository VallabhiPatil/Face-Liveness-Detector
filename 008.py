import cv2
import dlib
import numpy as np

# Load dlib's face detector and facial landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(r"C:\Users\LOQ\Documents\code\FLD\shape_predictor_68_face_landmarks.dat")

# Optical flow parameters
lk_params = dict(winSize=(15, 15), maxLevel=2, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 0.03))

# Function to detect and get landmark points
def get_landmark_points(gray, face):
    shape = predictor(gray, face)
    points = np.array([(shape.part(i).x, shape.part(i).y) for i in range(36, 48)], dtype=np.float32)  # Eyes and mouth
    return points

# Function to detect face liveness based on movement differences
def detect_liveness(prev_gray, gray, prev_points):
    new_points, st, err = cv2.calcOpticalFlowPyrLK(prev_gray, gray, prev_points, None, **lk_params)
    
    if new_points is None:
        return False  # No movement detected

    movement = np.linalg.norm(new_points - prev_points, axis=1)  # Calculate movement per landmark
    movement_diff = np.std(movement)  # Standard deviation of movement

    print(f"Movement Std Dev: {movement_diff:.4f}")  # Debugging info

    return movement_diff > 0.8  # Threshold for real vs. fake

# Initialize video capture
cap = cv2.VideoCapture(0)
_, prev_frame = cap.read()
prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    if len(faces) > 0:
        face = faces[0]  # Take the first detected face
        prev_points = get_landmark_points(prev_gray, face)

        if prev_points is not None and len(prev_points) > 0:
            is_real = detect_liveness(prev_gray, gray, prev_points)

            text = "Real Face" if is_real else "Fake Face (Photo/Video)"
            color = (0, 255, 0) if is_real else (0, 0, 255)

            cv2.putText(frame, text, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.imshow("Liveness Detection", frame)
    prev_gray = gray.copy()  # Update previous frame

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
