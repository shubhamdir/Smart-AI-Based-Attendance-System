import tkinter as tk
import subprocess
from stats import get_stats

root = tk.Tk()

root.title("SmartAttend AI")
root.geometry("900x650")
root.resizable(False, False)

# ---------------- FUNCTIONS ----------------

def register_student():
    subprocess.Popen(["python", "student_registration.py"])

def train_model():
    subprocess.Popen(["python", "train_model.py"])

def start_attendance():
    subprocess.Popen(["python", "attendance.py"])

def view_attendance():
    subprocess.Popen(["python", "view_attendance.py"])

def export_report():
    subprocess.Popen(["python", "export_report.py"])

def manage_students():
    subprocess.Popen(["python", "manage_students.py"])

def attendance_history():
    subprocess.Popen(["python", "attendance_history.py"])

def settings():
    print("Coming Soon")

def exit_app():
    root.destroy()

# ---------------- AUTO REFRESH STATS ----------------

def refresh_stats():

    total, present, absent = get_stats()

    card1.config(
        text=f"Students\n{total}"
    )

    card2.config(
        text=f"Present\n{present}"
    )

    card3.config(
        text=f"Absent\n{absent}"
    )

    root.after(
        5000,
        refresh_stats
    )

# ---------------- HEADER ----------------

title = tk.Label(
    root,
    text="SmartAttend AI",
    font=("Arial", 28, "bold")
)

title.pack(pady=(20, 5))

subtitle = tk.Label(
    root,
    text="Face Recognition Attendance System",
    font=("Arial", 12)
)

subtitle.pack()

# ---------------- STATS ----------------

stats_frame = tk.Frame(root)
stats_frame.pack(pady=20)

card1 = tk.Label(
    stats_frame,
    width=15,
    height=4,
    relief="ridge",
    font=("Arial", 12, "bold")
)

card1.grid(row=0, column=0, padx=10)

card2 = tk.Label(
    stats_frame,
    width=15,
    height=4,
    relief="ridge",
    font=("Arial", 12, "bold")
)

card2.grid(row=0, column=1, padx=10)

card3 = tk.Label(
    stats_frame,
    width=15,
    height=4,
    relief="ridge",
    font=("Arial", 12, "bold")
)

card3.grid(row=0, column=2, padx=10)

# ---------------- BUTTONS ----------------

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

buttons = [

    ("Register Student", register_student),
    ("Train Model", train_model),

    ("Start Attendance", start_attendance),
    ("View Attendance", view_attendance),

    ("Export Report", export_report),
    ("Manage Students", manage_students),

    ("Attendance History", attendance_history),
    ("Settings", settings)

]

row = 0
col = 0

for text, command in buttons:

    btn = tk.Button(
        button_frame,
        text=text,
        width=22,
        height=3,
        command=command
    )

    btn.grid(
        row=row,
        column=col,
        padx=10,
        pady=10
    )

    col += 1

    if col > 1:
        col = 0
        row += 1

# ---------------- EXIT ----------------

exit_btn = tk.Button(
    root,
    text="Exit",
    width=25,
    height=2,
    bg="red",
    fg="white",
    command=exit_app
)

exit_btn.pack(pady=20)

# Start auto refresh
refresh_stats()

root.mainloop()