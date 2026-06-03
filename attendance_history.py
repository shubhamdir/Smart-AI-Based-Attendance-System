import tkinter as tk
from tkinter import ttk
import sqlite3

root = tk.Tk()

root.title("Attendance History")
root.geometry("900x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Attendance History",
    font=("Arial", 18, "bold")
)

title.pack(pady=10)

columns = (
    "ID",
    "Name",
    "Date",
    "Time",
    "Status"
)

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

try:
    conn = sqlite3.connect("database/attendance.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM attendance ORDER BY date DESC, time DESC"
    )

    rows = cursor.fetchall()

    for row in rows:
        tree.insert(
            "",
            tk.END,
            values=row
        )

    conn.close()

except Exception as e:
    print("Error:", e)

root.mainloop()