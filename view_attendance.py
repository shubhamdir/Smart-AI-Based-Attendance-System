import tkinter as tk
from tkinter import ttk
import sqlite3

root = tk.Tk()

root.title("Attendance Records")
root.geometry("900x550")
root.resizable(False, False)

# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="Attendance Records",
    font=("Arial", 18, "bold")
)

title.pack(pady=10)

# ---------------- TABLE ----------------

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

# Headings
for col in columns:

    tree.heading(
        col,
        text=col
    )

    tree.column(
        col,
        width=160,
        anchor="center"
    )

# Scrollbar
scrollbar = ttk.Scrollbar(
    root,
    orient="vertical",
    command=tree.yview
)

tree.configure(
    yscrollcommand=scrollbar.set
)

tree.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

scrollbar.pack(
    side="right",
    fill="y"
)

# ---------------- DATABASE ----------------

try:

    conn = sqlite3.connect(
        "database/attendance.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM attendance
        ORDER BY date DESC, time DESC
        """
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

# ---------------- MAINLOOP ----------------

root.mainloop()