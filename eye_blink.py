import cv2
import mediapipe as mp
import math

mp_face_mesh = mp.tasks.vision.FaceLandmarker
BaseOptions = mp.tasks.BaseOptions
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

model_path = "face_landmarker.task"

options = FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.VIDEO,
    num_faces=1
)

landmarker = mp_face_mesh.create_from_options(options)

cap = cv2.VideoCapture(0)

blink_count = 0
blink_state = False
frame_id = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_id += 1

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    result = landmarker.detect_for_video(
        mp_image,
        frame_id * 33
    )

    if result.face_landmarks:

        landmarks = result.face_landmarks[0]

        left_top = landmarks[159]
        left_bottom = landmarks[145]

        left_left = landmarks[33]
        left_right = landmarks[133]

        h, w, _ = frame.shape

        vertical = math.dist(
            (left_top.x*w, left_top.y*h),
            (left_bottom.x*w, left_bottom.y*h)
        )

        horizontal = math.dist(
            (left_left.x*w, left_left.y*h),
            (left_right.x*w, left_right.y*h)
        )

        ratio = horizontal / vertical

        if ratio > 5.0:
            if not blink_state:
                blink_count += 1
                blink_state = True
        else:
            blink_state = False

        cv2.putText(
            frame,
            f"Blinks: {blink_count}",
            (30, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    cv2.imshow("Eye Blink Detection", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()