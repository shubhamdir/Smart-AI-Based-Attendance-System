import cv2
import sqlite3
from datetime import datetime
import winsound

# Load trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")

# Load labels
labels = {}

with open("trainer/labels.txt", "r") as f:
    for line in f:
        id_, name = line.strip().split(":")
        labels[int(id_)] = name

# Face detector
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Open camera
cam = cv2.VideoCapture(0)

cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cam.isOpened():
    print("Camera Not Found")
    exit()

last_detected = ""
def initialize_attendance():

    conn_students = sqlite3.connect(
        "database/students.db"
    )

    cur_students = conn_students.cursor()

    cur_students.execute(
        "SELECT name FROM students"
    )

    students = cur_students.fetchall()

    conn_students.close()

    conn_att = sqlite3.connect(
        "database/attendance.db"
    )

    cur_att = conn_att.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    current_time = datetime.now().strftime("%H:%M:%S")

    for student in students:

        student_name = student[0]

        cur_att.execute(
            """
            INSERT OR IGNORE INTO attendance
            (name,date,time,status)
            VALUES (?,?,?,?)
            """,
            (
                student_name,
                today,
                current_time,
                "Absent"
            )
        )

    conn_att.commit()
    conn_att.close()


initialize_attendance()


def mark_attendance(name):

    conn = sqlite3.connect(
        "database/attendance.db"
    )

    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    current_time = datetime.now().strftime("%H:%M:%S")

    cursor.execute(
        """
        UPDATE attendance
        SET status='Present',
            time=?
        WHERE name=? AND date=?
        """,
        (
            current_time,
            name,
            today
        )
    )

    conn.commit()
    conn.close()


while True:

    ret, img = cam.read()

    if not ret:
        print("Unable To Read Camera")
        break

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        id_, confidence = recognizer.predict(
            gray[y:y + h, x:x + w]
        )

        if confidence < 60:

            name = labels.get(
                id_,
                "Unknown"
            )

            if last_detected != name:
                winsound.Beep(1000, 300)
                last_detected = name

            mark_attendance(name)

            accuracy = round(100 - confidence)

            text = f"{name} ({accuracy}%)"

            cv2.rectangle(
                img,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        else:

            if last_detected != "unknown":
                winsound.Beep(400, 600)
                last_detected = "unknown"

            text = "Face Not Recognized"

            cv2.rectangle(
                img,
                (x, y),
                (x + w, y + h),
                (0, 0, 255),
                2
            )

        cv2.putText(
            img,
            text,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    if len(faces) == 0:
        last_detected = ""

    cv2.imshow(
        "SmartAttend AI",
        img
    )

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()