import streamlit as st
import cv2
import os
import pickle
import numpy as np
import pandas as pd

from datetime import datetime

# Fix for Keras 3 and Streamlit compatibility
os.environ["KERAS_BACKEND"] = "tensorflow"

from keras_facenet import FaceNet
from sklearn.metrics.pairwise import cosine_similarity

from enroll import enroll_student
from database import init_db, mark_attendance

init_db()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@st.cache_resource
def load_embedder():
    return FaceNet()

embedder = load_embedder()

EMBED_FILE = os.path.join(BASE_DIR, "embeddings", "embeddings.pkl")

st.set_page_config(
    page_title="AI Attendance System",
    layout="wide"
)

st.title("🎓 AI Attendance Monitoring System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Enroll Student",
        "Generate Embeddings",
        "Start Attendance"
    ]
)

if menu == "Enroll Student":

    st.header("Enroll Student")

    name = st.text_input("Student Name")

    if st.button("Capture Images"):

        enroll_student(name)

        st.success("Images Captured")


elif menu == "Generate Embeddings":

    embeddings = {}

    root = os.path.join(BASE_DIR, "data", "faces")

    for person in os.listdir(root):

        person_folder = os.path.join(root,person)
        if not os.path.isdir(person_folder):
            continue

        vectors = []

        for image in os.listdir(person_folder):

            path = os.path.join(person_folder,image)

            img = cv2.imread(path)
            if img is None:
                continue

            img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

            detections = embedder.extract(img, threshold=0.95)
            if len(detections) > 0:
                vectors.append(detections[0]['embedding'])

        if len(vectors) > 0:
            embeddings[person] = np.mean(vectors,axis=0)

    os.makedirs(os.path.dirname(EMBED_FILE), exist_ok=True)
    with open(EMBED_FILE,"wb") as f:
        pickle.dump(embeddings,f)

    st.success("Embeddings Created")

elif menu == "Start Attendance":

    if not os.path.exists(EMBED_FILE):

        st.error("Generate embeddings first")

    else:

        with open(EMBED_FILE,"rb") as f:
            known_embeddings = pickle.load(f)

        run = st.checkbox("Start Camera")

        frame_window = st.image([])

        cap = cv2.VideoCapture(0)

        while run:

            ret,frame = cap.read()
            if not ret:
                continue

            rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

            try:

                detections = embedder.extract(rgb, threshold=0.85)

                for detection in detections:
                    emb = detection['embedding']
                    box = detection['box']
                    x, y, w, h = box

                    best_name = "Unknown"
                    best_score = 0

                    for name,known_emb in known_embeddings.items():

                        score = cosine_similarity(
                            [emb],
                            [known_emb]
                        )[0][0]

                        if score > best_score:

                            best_score = score
                            best_name = name

                    if best_score > 0.75:

                        now = datetime.now()

                        mark_attendance(
                            best_name,
                            now.strftime("%Y-%m-%d"),
                            now.strftime("%H:%M:%S")
                        )
                        
                        color = (0, 255, 0)
                    else:
                        best_name = "Unknown"
                        color = (0, 0, 255)

                    cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                    cv2.putText(
                        frame,
                        f"{best_name} ({best_score:.2f})",
                        (x, max(30, y - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.9,
                        color,
                        2
                    )

            except Exception as e:
                pass

            frame_window.image(
                cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
            )

        cap.release()