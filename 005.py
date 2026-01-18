#reflection ,working ,redlight


import cv2
import numpy as np
import pygame
import screen_brightness_control as sbc
import dlib
import time

# Maximize screen brightness using screen-brightness-control library
def maximize_brightness():
    sbc.set_brightness(100)  # Set brightness to 100%

# Initialize dlib's face detector and facial landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(r"C:\Users\LOQ\Documents\code\FLD\shape_predictor_68_face_landmarks.dat")

# Initialize pygame for displaying a solid color
pygame.init()

# Set the screen to full screen
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

# Set the color to red (you can change it to any color you want)
color = (255, 0, 0)  # Red color (R, G, B)

# Fill the screen with red color
screen.fill(color)
pygame.display.update()

# Maximize screen brightness
maximize_brightness()

# Start webcam for reflection analysis
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Convert the frame to RGB for color processing
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Convert to grayscale for face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    for face in faces:
        landmarks = predictor(gray, face)

        # Example: Analyze the region around the eyes for red color reflection analysis
        left_eye = (landmarks.part(36).x, landmarks.part(36).y)
        right_eye = (landmarks.part(45).x, landmarks.part(45).y)

        # Extract the eye region (this region will reflect the red light from the screen)
        eye_region = frame[min(left_eye[1], right_eye[1]):max(left_eye[1], right_eye[1]),
                           min(left_eye[0], right_eye[0]):max(left_eye[0], right_eye[0])]
        
        # Convert eye region to HSV for easier red detection
        hsv_eye_region = cv2.cvtColor(eye_region, cv2.COLOR_BGR2HSV)
        
        # Define the range for detecting red color (in HSV)
        lower_red = np.array([0, 50, 50])
        upper_red = np.array([10, 255, 255])
        
        # Create a mask that detects red areas
        red_mask = cv2.inRange(hsv_eye_region, lower_red, upper_red)
        
        # Count how many red pixels are in the eye region
        red_pixel_count = np.sum(red_mask > 0)

        # If enough red pixels are detected in the eye region, it's likely a live face
        if red_pixel_count > 160:  # Adjust threshold based on testing
            cv2.putText(frame, "Reflection Detected: Live", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Potential Spoof: No Red Reflection", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Display the frame with the reflection analysis
    cv2.imshow("Reflection Analysis", frame)

    # Break if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
pygame.quit()
