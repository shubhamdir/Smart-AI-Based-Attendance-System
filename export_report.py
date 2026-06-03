import sqlite3
import pandas as pd
from datetime import datetime
import os
from tkinter import messagebox
import tkinter as tk

# Create hidden window
root = tk.Tk()
root.withdraw()

# Create reports folder
if not os.path.exists("reports"):
    os.makedirs("reports")

try:

    conn = sqlite3.connect(
        "database/attendance.db"
    )

    df = pd.read_sql_query(
        "SELECT * FROM attendance",
        conn
    )

    today = datetime.now().strftime(
        "%d_%m_%Y"
    )

    excel_file = (
        f"reports/attendance_{today}.xlsx"
    )

    csv_file = (
        f"reports/attendance_{today}.csv"
    )

    df.to_excel(
        excel_file,
        index=False
    )

    df.to_csv(
        csv_file,
        index=False
    )

    conn.close()

    messagebox.showinfo(
        "Report Generated",
        f"Excel File:\n{excel_file}\n\nCSV File:\n{csv_file}"
    )

except Exception as e:

    messagebox.showerror(
        "Error",
        str(e)
    )

root.destroy()