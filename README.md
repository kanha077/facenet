# AI Attendance System

Automated attendance monitoring using facial recognition, Streamlit, FaceNet, and SQLite.

## Run

```bash
pip install -r requirements.txt
streamlit run AI_Attendance_System/app.py
```

## Project Layout

- `AI_Attendance_System/app.py` - Streamlit entry point
- `AI_Attendance_System/enroll.py` - Webcam capture for student enrollment
- `AI_Attendance_System/database.py` - SQLite attendance storage
- `AI_Attendance_System/data/` - Captured face images
- `AI_Attendance_System/database/` - Local SQLite database file
- `AI_Attendance_System/embeddings/` - Saved face embeddings