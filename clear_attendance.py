import sqlite3

conn = sqlite3.connect("database/attendance.db")

cursor = conn.cursor()

cursor.execute("DELETE FROM attendance")

conn.commit()
conn.close()

print("Attendance Cleared")