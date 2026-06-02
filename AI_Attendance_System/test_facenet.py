import cv2
import numpy as np
from keras_facenet import FaceNet

embedder = FaceNet()
img = np.zeros((480, 640, 3), dtype=np.uint8)
detections = embedder.extract(img, threshold=0.95)
print(detections)
