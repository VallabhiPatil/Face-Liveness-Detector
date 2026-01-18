import cv2
import mediapipe as mp
import tkinter as tk
from tkinter import messagebox
import random
import threading
import time

# Initialize Mediapipe
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

# Actions for verification
ACTIONS = ["Blink Both Eyes", "Turn Left", "Turn Right", "Open Mouth"]

class FaceLivenessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Liveness Detection")
        self.root.geometry("500x300")

        self.label = tk.Label(root, text="Press Start to Begin Verification", font=("Arial", 14))
        self.label.pack(pady=20)

        self.timer_label = tk.Label(root, text="", font=("Arial", 12), fg="red")
        self.timer_label.pack(pady=10)

        self.start_button = tk.Button(root, text="Start Verification", font=("Arial", 12), command=self.start_verification)
        self.start_button.pack(pady=20)

        self.cap = cv2.VideoCapture(0)
        self.face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

        self.actions = random.sample(ACTIONS, 3)  # Pick 3 random actions
        self.current_action = 0
        self.action_results = []

    def start_verification(self):
        self.start_button.config(state=tk.DISABLED)
        self.label.config(text=f"Perform: {self.actions[self.current_action]}")
        threading.Thread(target=self.start_timer).start()
        threading.Thread(target=self.capture_action).start()

    def start_timer(self):
        for i in range(5, 0, -1):
            self.timer_label.config(text=f"Time left: {i} seconds")
            time.sleep(1)
        self.timer_label.config(text="Time's up!")

    def capture_action(self):
        start_time = time.time()
        action_performed = False

        while time.time() - start_time < 5:
            ret, frame = self.cap.read()
            if not ret:
                continue

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.face_mesh.process(frame_rgb)

            if results.multi_face_landmarks:
                for face_landmarks in results.multi_face_landmarks:
                    action_performed = self.detect_action(face_landmarks, self.actions[self.current_action])

            cv2.imshow("Webcam", frame)
            if action_performed:
                self.action_results.append(True)
                self.label.config(text="Action Done!")
                time.sleep(1)
                break

            cv2.waitKey(1)

        if not action_performed:
            self.action_results.append(False)
            self.label.config(text="Action Failed!")

        time.sleep(1)
        self.current_action += 1

        if self.current_action < 3:
            self.label.config(text=f"Perform: {self.actions[self.current_action]}")
            self.start_verification()
        else:
            self.final_verification()

    def detect_action(self, landmarks, action):
        if action == "Blink Both Eyes":
            left_eye = (landmarks.landmark[159].y - landmarks.landmark[145].y)  # Upper-lower lid distance
            right_eye = (landmarks.landmark[386].y - landmarks.landmark[374].y)
            return left_eye < 0.01 and right_eye < 0.01  # Eyes are closed

        elif action == "Turn Left":
            return landmarks.landmark[1].x < 0.4  # Nose landmark shifting left

        elif action == "Turn Right":
            return landmarks.landmark[1].x > 0.6  # Nose landmark shifting right

        elif action == "Open Mouth":
            mouth = landmarks.landmark[13].y - landmarks.landmark[14].y  # Distance between upper and lower lips
            return mouth > 0.05  # Mouth is open

        return False

    def final_verification(self):
        self.cap.release()
        cv2.destroyAllWindows()

        if all(self.action_results):
            messagebox.showinfo("Verification", "Face Liveness Verification Passed!")
        else:
            messagebox.showerror("Verification", "Verification Failed!")

        self.start_button.config(state=tk.NORMAL)
        self.label.config(text="Press Start to Begin Verification")
        self.action_results = []
        self.current_action = 0
        self.actions = random.sample(ACTIONS, 3)  # Reset actions

if __name__ == "__main__":
    root = tk.Tk()
    app = FaceLivenessApp(root)
    root.mainloop()
