import os
import csv
import cv2
import numpy as np

from ultralytics import YOLO


# ============================================================
# PATH
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

DATA_DIR = os.path.join(
    BASE_DIR,
    "data",
    "gesture_dataset"
)

DATASET_FILE = os.path.join(
    DATA_DIR,
    "gesture_data.csv"
)


# ============================================================
# SETTINGS
# ============================================================

SAMPLES_PER_GESTURE = 100

GESTURES = [
    "OPEN_PALM",
    "FIST",
    "POINT_LEFT",
    "POINT_RIGHT",
    "THUMBS_UP",
    "THUMBS_DOWN",
    "V_SIGN"
]


# ============================================================
# FEATURE EXTRACTION
# ============================================================

def extract_pose_features(keypoints):

    keypoints = np.array(
        keypoints,
        dtype=np.float32
    )

    if keypoints.shape[0] < 17:
        return None

    # YOLO COCO keypoints
    left_shoulder = keypoints[5]
    right_shoulder = keypoints[6]

    center = (
        left_shoulder +
        right_shoulder
    ) / 2

    shoulder_distance = np.linalg.norm(
        left_shoulder -
        right_shoulder
    )

    if shoulder_distance < 1e-6:
        return None

    normalized = (
        keypoints - center
    ) / shoulder_distance

    return normalized.flatten()


# ============================================================
# CREATE DATASET DIRECTORY
# ============================================================

os.makedirs(
    DATA_DIR,
    exist_ok=True
)


# ============================================================
# YOLO MODEL
# ============================================================

print("Loading YOLO Pose model...")

model = YOLO("yolo26n-pose.pt")

print("YOLO loaded successfully.")


# ============================================================
# CAMERA
# ============================================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():

    print("ERROR: Camera could not be opened.")

    exit()


# ============================================================
# CSV FILE
# ============================================================

file_exists = os.path.exists(
    DATASET_FILE
)

csv_file = open(
    DATASET_FILE,
    "a",
    newline=""
)

writer = csv.writer(
    csv_file
)


# ============================================================
# HEADER
# ============================================================

if not file_exists:

    header = [
        f"feature_{i}"
        for i in range(34)
    ]

    header.append("gesture")

    writer.writerow(header)


# ============================================================
# COLLECT DATA
# ============================================================

print("\nGesture Data Collection")
print("=======================")

print("\nGestures:")

for i, gesture in enumerate(GESTURES, 1):

    print(
        f"{i}. {gesture}"
    )


print("\nPress Q to quit.")


for gesture in GESTURES:

    print("\n--------------------------------")
    print(f"Prepare gesture: {gesture}")
    print("--------------------------------")

    input(
        "Press ENTER when ready..."
    )

    count = 0

    while count < SAMPLES_PER_GESTURE:

        success, frame = cap.read()

        if not success:

            print(
                "Unable to read camera frame."
            )

            break

        frame = cv2.flip(
            frame,
            1
        )

        # ----------------------------------------------------
        # YOLO
        # ----------------------------------------------------

        results = model.predict(
            frame,
            conf=0.5,
            verbose=False
        )

        features = None

        if results:

            result = results[0]

            if (
                result.keypoints is not None
                and len(result.keypoints) > 0
            ):

                keypoints = (
                    result.keypoints.xy[0]
                    .cpu()
                    .numpy()
                )

                features = extract_pose_features(
                    keypoints
                )

                frame = result.plot()

        # ----------------------------------------------------
        # SAVE FEATURE
        # ----------------------------------------------------

        if features is not None:

            row = (
                features.tolist()
                + [gesture]
            )

            writer.writerow(row)

            count += 1

        # ----------------------------------------------------
        # DISPLAY
        # ----------------------------------------------------

        cv2.rectangle(
            frame,
            (20, 20),
            (500, 100),
            (10, 25, 45),
            -1
        )

        cv2.putText(
            frame,
            f"Gesture: {gesture}",
            (35, 55),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 220, 220),
            2
        )

        cv2.putText(
            frame,
            f"Samples: {count}/{SAMPLES_PER_GESTURE}",
            (35, 85),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            1
        )

        cv2.imshow(
            "NexaPulse Gesture Data Collection",
            frame
        )

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            cap.release()
            csv_file.close()
            cv2.destroyAllWindows()

            print("\nCollection stopped.")

            exit()

    print(
        f"{gesture}: {count} samples collected."
    )


# ============================================================
# CLOSE
# ============================================================

cap.release()

csv_file.close()

cv2.destroyAllWindows()

print("\n===================================")
print("Gesture dataset collection complete")
print("===================================")

print(
    f"Dataset saved at:\n{DATASET_FILE}"
)