# 🎓 AI Attendance System

An automated attendance monitoring system that leverages facial recognition to identify individuals and log their attendance in real-time. Built with Streamlit, FaceNet, and SQLite.

## 🌟 Features

- **Student Enrollment:** Capture images directly from your webcam to enroll new students.
- **Automated Embedding Generation:** Convert captured face images into mathematical representations (embeddings) using the FaceNet model.
- **Real-time Attendance:** Uses the webcam to detect faces, recognize enrolled students via cosine similarity, and mark attendance automatically.
- **Persistent Database:** Stores attendance logs (Name, Date, Time) in a local SQLite database.
- **Modern UI:** A clean, easy-to-use web interface built with Streamlit.

## 🛠️ Tech Stack

- **Frontend:** [Streamlit](https://streamlit.io/)
- **Facial Recognition:** [Keras-FaceNet](https://pypi.org/project/keras-facenet/) (InceptionResNetV1)
- **Computer Vision:** [OpenCV](https://opencv.org/)
- **Database:** SQLite
- **Machine Learning Libraries:** TensorFlow, Keras 3, Scikit-learn, NumPy, Pandas

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Webcam

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd AI_Attendance_System
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install streamlit opencv-python keras-facenet tensorflow scikit-learn pandas numpy
   ```

## 📖 Usage

Run the application using Streamlit:

```bash
streamlit run app.py
```

### Workflow:

1.  **Enroll Student:** 
    - Enter the student's name in the sidebar menu.
    - Click "Capture Images". The webcam will take 20 photos and save them in `data/faces/<name>`.
2.  **Generate Embeddings:**
    - Go to the "Generate Embeddings" section.
    - Click the button to process all enrolled faces. This creates a `embeddings/embeddings.pkl` file used for recognition.
3.  **Start Attendance:**
    - Navigate to "Start Attendance".
    - Check the "Start Camera" box.
    - The system will highlight detected faces and display the recognized name. If the confidence (cosine similarity) is high enough, attendance is recorded in the database.

## 📁 Project Structure

```text
AI_Attendance_System/
├── app.py              # Main Streamlit application
├── enroll.py           # Logic for capturing enrollment images
├── database.py         # SQLite database initialization and marking attendance
├── data/               # Raw face images organized by person
├── database/           # SQLite database file (attendance.db)
└── embeddings/         # Saved face embeddings (embeddings.pkl)
```

## 🔧 Important Note on Keras 3 Compatibility

This project includes a specific fix for **Keras 3** and **Streamlit** compatibility. If you encounter issues with `name_scope_stack` or `NoneType` errors, ensure that the model initialization in `app.py` uses `@st.cache_resource` and that the `KERAS_BACKEND` is explicitly set to `tensorflow`.

## 📜 License

This project is open-source and available under the MIT License.
