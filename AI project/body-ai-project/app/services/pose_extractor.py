import cv2
import mediapipe as mp
import numpy as np

mp_pose = mp.solutions.pose


def extract_pose_features(image_bytes: bytes):
    np_arr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    if image is None:
        return {
            "detected": False,
            "message": "Không đọc được ảnh"
        }

    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    with mp_pose.Pose(static_image_mode=True, model_complexity=1) as pose:
        results = pose.process(image_rgb)

    if not results.pose_landmarks:
        return {
            "detected": False,
            "message": "Không phát hiện được cơ thể"
        }

    landmarks = results.pose_landmarks.landmark

    left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER]
    right_shoulder = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER]
    left_hip = landmarks[mp_pose.PoseLandmark.LEFT_HIP]
    right_hip = landmarks[mp_pose.PoseLandmark.RIGHT_HIP]

    shoulder_width = abs(left_shoulder.x - right_shoulder.x)
    hip_width = abs(left_hip.x - right_hip.x)
    shoulder_slope = abs(left_shoulder.y - right_shoulder.y)

    return {
        "detected": True,
        "shoulder_width_ratio": round(float(shoulder_width), 4),
        "hip_width_ratio": round(float(hip_width), 4),
        "shoulder_slope": round(float(shoulder_slope), 4)
    }
