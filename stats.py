import sqlite3
from datetime import datetime


def get_stats():

    today = datetime.now().strftime("%Y-%m-%d")

    # Get all students
    conn = sqlite3.connect("database/students.db")
    cur = conn.cursor()

    cur.execute("SELECT name FROM students")

    students = cur.fetchall()

    total_students = len(students)

    conn.close()

    # Count Present and Absent
    conn = sqlite3.connect("database/attendance.db")
    cur = conn.cursor()

    present = 0
    absent = 0

    for student in students:

        student_name = student[0]

        cur.execute(
            """
            SELECT status
            FROM attendance
            WHERE name=? AND date=?
            """,
            (student_name, today)
        )

        row = cur.fetchone()

        if row:

            if row[0] == "Present":
                present += 1
            else:
                absent += 1

        else:
            absent += 1

    conn.close()

    return total_students, present, absent