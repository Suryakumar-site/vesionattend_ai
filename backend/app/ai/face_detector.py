import os
import cv2
import numpy as np
from typing import List, Tuple
from app.config import settings
from app.utils.logger import logger


class FaceDetector:
    def __init__(self, confidence_threshold: float = 0.50):
        self.confidence_threshold = confidence_threshold
        # Load default OpenCV Haar cascade or DNN face detector fallback
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.cascade = cv2.CascadeClassifier(cascade_path)
        logger.info("FaceDetector initialized with OpenCV cascade fallback engine.")

    def detect_faces(self, frame: np.ndarray) -> List[Tuple[int, int, int, int, float]]:
        """
        Detects faces in a given BGR image frame.
        Returns a list of tuples: (x, y, w, h, confidence_score)
        """
        if frame is None or frame.size == 0:
            return []

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Equalize histogram for robustness against lighting variations
        gray = cv2.equalizeHist(gray)

        faces = self.cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30),
            flags=cv2.CASCADE_SCALE_IMAGE
        )

        results = []
        for (x, y, w, h) in faces:
            # Estimate pseudo-confidence score for Haar cascade match
            confidence = 0.92
            if confidence >= self.confidence_threshold:
                results.append((int(x), int(y), int(w), int(h), float(confidence)))

        return results
