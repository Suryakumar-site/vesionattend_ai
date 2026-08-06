import cv2
import numpy as np
from typing import Dict, List, Any, Tuple
from app.ai.face_detector import FaceDetector
from app.ai.liveness_detector import LivenessDetector
from app.ai.face_recognizer import FaceRecognizer
from app.ai.vector_store import VectorStore
from app.config import settings
from app.utils.logger import logger


class StreamProcessor:
    def __init__(self):
        self.detector = FaceDetector(confidence_threshold=settings.YOLO_CONFIDENCE_THRESHOLD)
        self.liveness = LivenessDetector(threshold=settings.LIVENESS_THRESHOLD)
        self.recognizer = FaceRecognizer()
        self.vector_store = VectorStore()

    def process_frame(self, frame: np.ndarray, draw_hud: bool = True) -> Tuple[np.ndarray, List[Dict[str, Any]]]:
        """
        Processes a single frame for detection, liveness verification, and identity recognition.
        Returns:
            annotated_frame: Frame with HUD bounding boxes and text labels.
            detections: List of dicts containing bbox, student_id, confidence, liveness_score, is_live.
        """
        if frame is None or frame.size == 0:
            return frame, []

        annotated_frame = frame.copy() if draw_hud else frame
        raw_faces = self.detector.detect_faces(frame)
        detections = []

        h, w, _ = frame.shape

        for (x, y, fw, fh, det_conf) in raw_faces:
            # Expand bounding box slightly for better crop quality
            pad_x = int(fw * 0.1)
            pad_y = int(fh * 0.1)
            x1 = max(0, x - pad_x)
            y1 = max(0, y - pad_y)
            x2 = min(w, x + fw + pad_x)
            y2 = min(h, y + fh + pad_y)

            face_crop = frame[y1:y2, x1:x2]

            # 1. Anti-spoofing check
            liveness_score = self.liveness.evaluate_liveness(face_crop)
            is_live_flag = liveness_score >= self.liveness.threshold

            matched_student_id = None
            match_confidence = 0.0

            # 2. Recognition matching if liveness check passes
            if is_live_flag:
                try:
                    embedding = self.recognizer.extract_embedding(face_crop)
                    matches = self.vector_store.search(embedding, top_k=1, threshold=settings.FACE_MATCH_THRESHOLD)
                    if matches:
                        matched_student_id, match_confidence = matches[0]
                except Exception as e:
                    logger.error(f"Error during recognition matching: {e}")

            det_info = {
                "bbox": [x, y, fw, fh],
                "student_id": matched_student_id,
                "confidence": match_confidence,
                "liveness_score": liveness_score,
                "is_live": is_live_flag
            }
            detections.append(det_info)

            # Draw HUD elements if enabled
            if draw_hud:
                color = (0, 255, 0) if (is_live_flag and matched_student_id) else ((0, 165, 255) if is_live_flag else (0, 0, 255))
                cv2.rectangle(annotated_frame, (x, y), (x + fw, y + fh), color, 2)
                
                label = f"{matched_student_id[:8] if matched_student_id else 'Unknown'} | Live: {int(liveness_score * 100)}%"
                cv2.putText(annotated_frame, label, (x, max(20, y - 10)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        return annotated_frame, detections
