import tkinter as tk
from tkinter import messagebox
import sqlite3
import os
import shutil

root = tk.Tk()

root.title("Manage Students")
root.geometry("500x400")
root.resizable(False, False)

# Student List
listbox = tk.Listbox(
    root,
    width=40,
    height=15,
    font=("Arial", 12)
)

listbox.pack(pady=20)


def load_students():

    listbox.delete(0, tk.END)

    conn = sqlite3.connect("database/students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM students")

    students = cursor.fetchall()

    conn.close()

    for student in students:
        listbox.insert(tk.END, student[0])


def delete_student():

    selected = listbox.curselection()

    if not selected:
        messagebox.showerror(
            "Error",
            "Please select a student"
        )
        return

    student_name = listbox.get(selected[0])

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Delete {student_name}?"
    )

    if not confirm:
        return

    # Delete from database
    conn = sqlite3.connect("database/students.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE name=?",
        (student_name,)
    )

    conn.commit()
    conn.close()

    # Delete dataset folder
    folder_path = f"dataset/{student_name}"

    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)

    load_students()

    messagebox.showinfo(
        "Success",
        f"{student_name} deleted successfully"
    )


# Buttons
btn_delete = tk.Button(
    root,
    text="Delete Student",
    width=20,
    height=2,
    command=delete_student
)

btn_delete.pack(pady=5)

btn_refresh = tk.Button(
    root,
    text="Refresh",
    width=20,
    height=2,
    command=load_students
)

btn_refresh.pack(pady=5)

# Load students when app starts
load_students()

root.mainloop()