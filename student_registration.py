import tkinter as tk
from tkinter import messagebox
import cv2
import os
import sqlite3

def capture_face():

    name = entry.get().strip()

    if name == "":
        messagebox.showerror(
            "Error",
            "Please Enter Student Name"
        )
        return

    conn = sqlite3.connect("database/students.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR IGNORE INTO students(name) VALUES(?)",
        (name,)
    )

    conn.commit()
    conn.close()

    path = f"dataset/{name}"

    if not os.path.exists(path):
        os.makedirs(path)

    cam = cv2.VideoCapture(0)

    cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not cam.isOpened():
        messagebox.showerror(
            "Error",
            "Camera Not Found"
        )
        return

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    count = 0

    while True:

        ret, img = cam.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2GRAY
        )

        faces = detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:

            count += 1

            cv2.imwrite(
                f"{path}/{count}.jpg",
                gray[y:y+h, x:x+w]
            )

            cv2.rectangle(
                img,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                img,
                f"Images: {count}/100",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        cv2.imshow(
            "Face Registration",
            img
        )

        if cv2.waitKey(1) == 27:
            break

        if count >= 100:
            break

    cam.release()
    cv2.destroyAllWindows()

    messagebox.showinfo(
        "Success",
        f"{count} Images Captured For {name}"
    )

    entry.delete(0, tk.END)

root = tk.Tk()

root.title("Register Student")
root.geometry("400x250")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Register Student",
    font=("Arial", 18, "bold")
)

title.pack(pady=15)

label = tk.Label(
    root,
    text="Student Name",
    font=("Arial", 11)
)

label.pack()

entry = tk.Entry(
    root,
    width=35
)

entry.pack(pady=10)

btn = tk.Button(
    root,
    text="Start Face Capture",
    width=20,
    height=2,
    command=capture_face
)

btn.pack(pady=20)

root.mainloop()