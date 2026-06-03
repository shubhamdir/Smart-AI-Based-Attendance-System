import cv2
import os
import numpy as np
from PIL import Image
import tkinter as tk
from tkinter import messagebox

dataset_path = "dataset"

faces = []
ids = []

label_map = {}
current_id = 0

try:

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    for person_name in os.listdir(dataset_path):

        person_folder = os.path.join(
            dataset_path,
            person_name
        )

        if not os.path.isdir(person_folder):
            continue

        label_map[current_id] = person_name

        for image_name in os.listdir(person_folder):

            image_path = os.path.join(
                person_folder,
                image_name
            )

            image = Image.open(
                image_path
            ).convert("L")

            image_np = np.array(
                image,
                "uint8"
            )

            faces.append(image_np)
            ids.append(current_id)

        current_id += 1

    if len(faces) == 0:

        root = tk.Tk()
        root.withdraw()

        messagebox.showerror(
            "Training Error",
            "No face images found in dataset."
        )

        root.destroy()
        exit()

    recognizer.train(
        faces,
        np.array(ids)
    )

    if not os.path.exists("trainer"):
        os.makedirs("trainer")

    recognizer.save(
        "trainer/trainer.yml"
    )

    with open(
        "trainer/labels.txt",
        "w"
    ) as f:

        for key, value in label_map.items():

            f.write(
                f"{key}:{value}\n"
            )

    root = tk.Tk()
    root.withdraw()

    messagebox.showinfo(
        "Training Complete",
        f"Model Trained Successfully\n\nStudents Trained: {len(label_map)}"
    )

    root.destroy()

except Exception as e:

    root = tk.Tk()
    root.withdraw()

    messagebox.showerror(
        "Training Error",
        str(e)
    )

    root.destroy()