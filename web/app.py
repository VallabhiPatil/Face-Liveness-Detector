import cv2
import mediapipe as mp
import random
import threading
import time
from flask import Flask, render_template, Response, jsonify

app = Flask(__name__)

# Initialize Mediapipe Face Mesh
mp_face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)
mp_drawing = mp.solutions.drawing_utils

# Define actions
actions = ["Look Left", "Blink", "Open Mouth"]
selected_actions = random.sample(actions, 2)  # Pick 2 random actions
action_index = 0
action_completed = {action: False for action in selected_actions}
current_action = ""
action_status = "Waiting"
cap = cv2.VideoCapture(0)

# Face movement tracking
nose_x_initial = None
look_left_frames = 0
look_right_detected = False

def detect_action(frame):
    global action_completed, action_index, action_status, current_action
    global look_left_frames, nose_x_initial, look_right_detected

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = mp_face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        landmarks = results.multi_face_landmarks[0].landmark

        # **1. Look Left Detection**
        if current_action == "Look Left" and not action_completed["Look Left"]:
            nose_x = landmarks[1].x  # Nose tip

            if nose_x_initial is None:
                nose_x_initial = nose_x  # Store initial position

            if nose_x < nose_x_initial - 0.06:  # Must move left significantly
                look_left_frames += 1
                look_right_detected = False
            elif nose_x > nose_x_initial + 0.02:  # Moving right resets
                look_right_detected = True
                look_left_frames = 0

            if look_left_frames > 5 and not look_right_detected:
                action_completed["Look Left"] = True
                action_status = "Action Done"

        # **2. Blink Detection**
        if current_action == "Blink" and not action_completed["Blink"]:
            left_eye_top = landmarks[159].y
            left_eye_bottom = landmarks[145].y
            right_eye_top = landmarks[386].y
            right_eye_bottom = landmarks[374].y

            if (abs(left_eye_top - left_eye_bottom) < 0.02 and 
                abs(right_eye_top - right_eye_bottom) < 0.02):
                action_completed["Blink"] = True
                action_status = "Action Done"

        # **3. Open Mouth Detection**
        if current_action == "Open Mouth" and not action_completed["Open Mouth"]:
            upper_lip = landmarks[13].y
            lower_lip = landmarks[14].y
            if abs(upper_lip - lower_lip) > 0.06:
                action_completed["Open Mouth"] = True
                action_status = "Action Done"

def video_feed():
    global action_status, current_action

    while True:
        success, frame = cap.read()
        if not success:
            break

        detect_action(frame)

        results = mp_face_mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                mp_drawing.draw_landmarks(frame, face_landmarks)

        cv2.putText(frame, f"Action: {current_action}", (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Status: {action_status}", (50, 100), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

        _, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    return Response(video_feed(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/start')
def start_liveness():
    global action_index, action_completed, current_action, action_status

    action_index = 0
    action_completed = {action: False for action in selected_actions}
    
    def run_liveness():
        global action_index, current_action, action_status

        for i in range(len(selected_actions)):
            current_action = selected_actions[action_index]
            action_status = "Waiting for action..."
            start_time = time.time()

            while time.time() - start_time < 5:
                if action_completed[current_action]:
                    break  # Stop waiting if user completes action
            
            if action_completed[current_action]:
                action_status = "Action Done"
            else:
                action_status = "Action Failed"

            time.sleep(2)
            action_index += 1

        passed = sum(action_completed.values()) == len(selected_actions)
        app.config['LIVENESS_RESULT'] = "Verified" if passed else "Failed"

    threading.Thread(target=run_liveness).start()
    return jsonify({"status": "Started", "actions": selected_actions})

@app.route('/result')
def get_result():
    return jsonify({"result": app.config.get('LIVENESS_RESULT', "Pending")})

if __name__ == '__main__':
    try:
        app.run(debug=True)
    finally:
        cap.release()
