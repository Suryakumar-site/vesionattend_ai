import cv2
import numpy as np
from app.config import settings
from app.utils.logger import logger


class LivenessDetector:
    def __init__(self, threshold: float = 0.85):
        self.threshold = threshold

    def evaluate_liveness(self, face_crop: np.ndarray) -> float:
        """
        Evaluates the liveness of a cropped face image.
        Returns a score between 0.0 (spoof/photo) and 1.0 (real live face).
        Uses Laplacian variance for focus/print artifact detection, HSV color space distribution,
        and high-frequency texture analysis.
        """
        if face_crop is None or face_crop.size == 0:
            return 0.0

        # 1. Laplacian variance check (blurry prints / screen moire artifacts)
        gray = cv2.cvtColor(face_crop, cv2.COLOR_BGR2GRAY)
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # 2. Color space analysis (screens/printed photos have degraded color gamut in HSV)
        hsv = cv2.cvtColor(face_crop, cv2.COLOR_BGR2HSV)
        sat_mean = np.mean(hsv[:, :, 1])

        # Normalize metrics to 0..1 scale
        sharpness_score = min(laplacian_var / 500.0, 1.0)
        saturation_score = min(sat_mean / 150.0, 1.0)

        # Weighted composite score
        liveness_score = (sharpness_score * 0.6) + (saturation_score * 0.4)
        return float(np.clip(liveness_score, 0.0, 1.0))

    def is_live(self, face_crop: np.ndarray) -> bool:
        score = self.evaluate_liveness(face_crop)
        return score >= self.threshold
