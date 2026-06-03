# SmartAttend AI 🎓

## Overview

SmartAttend AI is an AI-powered Face Recognition Attendance Management System developed using Python, OpenCV, SQLite, and Tkinter. The application automates attendance tracking by recognizing registered faces through a webcam and marking attendance in real time.

The system eliminates manual attendance processes, improves accuracy, and provides an easy-to-use dashboard for managing students, viewing attendance records, and generating reports. SmartAttend AI demonstrates the practical use of Artificial Intelligence, Computer Vision, Database Management, and Desktop Application Development.

---

## Features

✅ Face Registration with Webcam

✅ Automatic Face Dataset Creation

✅ Automatic Model Training

✅ Real-Time Face Recognition

✅ Automatic Present/Absent Marking

✅ Student Management Module

✅ Attendance History Tracking

✅ Attendance Statistics Dashboard

✅ Excel Report Generation

✅ CSV Report Generation

✅ SQLite Database Storage

✅ Audio Alerts for Recognition Status

✅ User-Friendly Tkinter Interface

---

## Technologies Used

- Python
- OpenCV
- SQLite
- Tkinter
- NumPy
- Pillow (PIL)
- Pandas

---

## Project Structure

```text
SmartAttendAI/
│
├── dashboard.py
├── attendance.py
├── student_registration.py
├── manage_students.py
├── view_attendance.py
├── attendance_history.py
├── export_report.py
├── train_model.py
├── stats.py
│
├── database/
├── dataset/
├── trainer/
├── reports/
├── sounds/
│
└── background.jpg
```

---

## How It Works

### Step 1: Register Student

The administrator enters a student's name and captures face images using the webcam. The system automatically stores the captured images inside the dataset folder.

### Step 2: Train the Model

The captured images are used to train an LBPH (Local Binary Pattern Histogram) face recognition model. The trained model is stored inside the trainer folder.

### Step 3: Start Attendance

The attendance module activates the webcam and performs real-time face recognition. When a registered student is recognized, attendance is automatically marked as Present.

### Step 4: View Records

Attendance records can be viewed through the dashboard. All attendance data is stored securely in an SQLite database.

### Step 5: Export Reports

Attendance records can be exported in both Excel (.xlsx) and CSV (.csv) formats for reporting and analysis.

---

## Key Learning Outcomes

- Artificial Intelligence Applications
- Face Recognition Systems
- Computer Vision with OpenCV
- Database Management using SQLite
- Python GUI Development with Tkinter
- Real-Time Camera Processing
- Report Generation and Data Analysis

---

## Future Improvements

- Face Angle Validation
- Anti-Spoofing Detection
- Multi-Camera Support
- Cloud Database Integration
- Web-Based Dashboard
- Mobile Application Support
- PyQt6 Professional User Interface

---

## Author

**Shubham Dash**

B.Sc. Information Technology | MBA Data Science Student

---

## License

This project is developed for educational, learning, and portfolio purposes.
