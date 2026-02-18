import cv2
import mediapipe as mp

# Inisialisasi MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = pose.process(imgRGB)

    if results.pose_landmarks:
        mp_draw.draw_landmarks(img, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        h, w, _ = img.shape

        # Landmark tangan kanan
        right_shoulder = results.pose_landmarks.landmark[12]
        right_wrist = results.pose_landmarks.landmark[16]

        # Landmark tangan kiri
        left_shoulder = results.pose_landmarks.landmark[11]
        left_wrist = results.pose_landmarks.landmark[15]

        # Konversi ke pixel
        r_shoulder_y = int(right_shoulder.y * h)
        r_wrist_y = int(right_wrist.y * h)

        l_shoulder_y = int(left_shoulder.y * h)
        l_wrist_y = int(left_wrist.y * h)

        # Deteksi tangan kiri
        if r_wrist_y < r_shoulder_y:
            cv2.putText(img, "TANGAN KIRI TERANGKAT",
                        (30,50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, (0,255,0), 2)

        # Deteksi tangan kanan
        if l_wrist_y < l_shoulder_y:
            cv2.putText(img, "TANGAN KANAN TERANGKAT",
                        (30,90),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, (255,0,0), 2)

    cv2.imshow("Deteksi Angkat Tangan", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
