import cv2
import numpy as np
import pygame
import screen_brightness_control as sbc
import dlib
import time

# ========== PARAMETERS ==========
RED_RATIO_THRESHOLD = 0.045  # At least 10% of the face should have red pixels
ANALYSIS_DELAY = 2  # Time in seconds to wait before analysis starts

# ========== SCREEN BRIGHTNESS & RED SCREEN ==========
def maximize_brightness():
    """Sets the screen brightness to maximum."""
    sbc.set_brightness(100)

def show_red_screen():
    """Displays a full-screen red color using Pygame."""
    pygame.init()
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    screen.fill((255, 0, 0))  # Red color
    pygame.display.update()

# ========== FACE DETECTION & ANALYSIS ==========
# Load dlib's face detector and landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(r"C:\Users\LOQ\Documents\code\FLD\shape_predictor_68_face_landmarks.dat")

# Start red screen and maximize brightness
maximize_brightness()
show_red_screen()
time.sleep(ANALYSIS_DELAY)  # Allow time for red light adaptation

# Start webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    for face in faces:
        # Extract face region
        x, y, w, h = face.left(), face.top(), face.width(), face.height()
        face_region = frame[y:y+h, x:x+w]

        if face_region.size == 0:
            continue  # Skip if face region is empty

        # Convert face region to HSV
        hsv_face_region = cv2.cvtColor(face_region, cv2.COLOR_BGR2HSV)

        # Define red color range (two ranges to cover different shades of red)
        lower_red1 = np.array([170, 50, 50])
        upper_red1 = np.array([180, 255, 255])
        lower_red2 = np.array([170, 50, 50])
        upper_red2 = np.array([180, 255, 255])

        # Create red masks
        mask1 = cv2.inRange(hsv_face_region, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv_face_region, lower_red2, upper_red2)
        red_mask = mask1 + mask2  # Combine both masks

        # Count total and red pixels in the face region
        total_pixels = w * h  # Total pixels in the face region
        red_pixel_count = np.sum(red_mask > 0)
        red_ratio = red_pixel_count / total_pixels  # Compute ratio

        # Display analysis result based on red ratio
        if red_ratio > RED_RATIO_THRESHOLD:
            text = "Real Face Detected ✅"
            color = (0, 255, 0)  # Green
        else:
            text = "Potential Spoof ❌"
            color = (0, 0, 255)  # Red

        # Draw rectangle around the face
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
        cv2.putText(frame, f"{text} ({red_ratio:.2f})", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    # Show the frame
    cv2.imshow("Whole Face Reflection Analysis", frame)

    # Quit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
pygame.quit()
