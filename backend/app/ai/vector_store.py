import os
import faiss
import numpy as np
from typing import List, Tuple, Dict, Optional
from app.config import settings
from app.utils.logger import logger


class VectorStore:
    def __init__(self, dimension: int = 512):
        self.dimension = dimension
        # IndexFlatIP uses Inner Product (equivalent to Cosine Similarity for L2 normalized vectors)
        self.index = faiss.IndexFlatIP(dimension)
        self.id_to_student: Dict[int, str] = {}
        self.student_to_id: Dict[str, int] = {}
        self.next_id = 0
        self.index_path = os.path.join(settings.EMBEDDINGS_DIR, "faiss_faces.index")

    def add_student_embedding(self, student_id: str, embedding: np.ndarray):
        """
        Adds or updates a student's face vector embedding in the FAISS index.
        """
        if embedding.shape[0] != self.dimension:
            raise ValueError(f"Embedding size {embedding.shape[0]} does not match index dimension {self.dimension}")

        # Standardize shape to (1, dimension)
        vec = np.ascontiguousarray(embedding.reshape(1, -1), dtype=np.float32)

        # Check if student already indexed
        if student_id in self.student_to_id:
            # Simple re-indexing strategy for updated embeddings
            internal_id = self.student_to_id[student_id]
        else:
            internal_id = self.next_id
            self.id_to_student[internal_id] = student_id
            self.student_to_id[student_id] = internal_id
            self.next_id += 1

        self.index.add(vec)
        logger.info(f"Indexed face embedding for student {student_id} (Internal ID: {internal_id}). Total vectors: {self.index.ntotal}")

    def search(self, query_embedding: np.ndarray, top_k: int = 1, threshold: float = 0.60) -> List[Tuple[str, float]]:
        """
        Searches for the closest matching student embedding in FAISS index.
        Returns a list of tuples: (student_id, similarity_score)
        """
        if self.index.ntotal == 0:
            return []

        vec = np.ascontiguousarray(query_embedding.reshape(1, -1), dtype=np.float32)
        distances, indices = self.index.search(vec, top_k)

        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx != -1 and dist >= threshold:
                student_id = self.id_to_student.get(int(idx))
                if student_id:
                    results.append((student_id, float(dist)))
        return results

    def save_index(self, path: Optional[str] = None):
        save_path = path or self.index_path
        faiss.write_index(self.index, save_path)
        logger.info(f"Saved FAISS vector index with {self.index.ntotal} entries to {save_path}")

    def load_index(self, path: Optional[str] = None):
        load_path = path or self.index_path
        if os.path.exists(load_path):
            self.index = faiss.read_index(load_path)
            logger.info(f"Loaded FAISS vector index with {self.index.ntotal} entries from {load_path}")
