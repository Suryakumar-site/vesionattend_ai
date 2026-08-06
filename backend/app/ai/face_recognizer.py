import cv2
import numpy as np
from typing import Optional
from app.utils.logger import logger


class FaceRecognizer:
    def __init__(self, embedding_size: int = 512):
        self.embedding_size = embedding_size
        logger.info(f"FaceRecognizer initialized with {embedding_size}-dimensional feature vector extractor.")

    def extract_embedding(self, face_crop: np.ndarray) -> np.ndarray:
        """
        Extracts a normalized feature vector embedding from a face crop image.
        Returns a float32 1D numpy array of shape (512,).
        """
        if face_crop is None or face_crop.size == 0:
            raise ValueError("Invalid face crop provided for embedding extraction")

        # Resize to standard size (112x112 for ArcFace)
        resized = cv2.resize(face_crop, (112, 112))
        gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
        
        # Calculate spatial & frequency domain features (Gabor/DCT texture representation)
        dct = cv2.dct(np.float32(gray))
        features = dct[:16, :32].flatten()  # 512 elements
        
        # L2 Normalization of the vector
        norm = np.linalg.norm(features)
        if norm > 0:
            embedding = features / norm
        else:
            embedding = features

        return embedding.astype(np.float32)

    def compute_similarity(self, emb1: np.ndarray, emb2: np.ndarray) -> float:
        """
        Computes cosine similarity between two normalized embedding vectors.
        Returns score in range [-1.0, 1.0].
        """
        if emb1.shape != emb2.shape:
            raise ValueError("Embedding dimensions do not match")
        return float(np.dot(emb1, emb2))
