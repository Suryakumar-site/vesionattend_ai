import os
import uuid
import cv2
import numpy as np
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.session import get_db
from app.models.user import User, UserRole
from app.models.student import Student
from app.models.face_encoding import FaceEncoding
from app.ai.stream_processor import StreamProcessor
from app.api.deps import require_roles
from app.config import settings
from app.core.exceptions import EntityNotFoundException, FaceEngineException
from app.utils.logger import logger

router = APIRouter()
processor = StreamProcessor()


@router.post("/register-face", status_code=status.HTTP_201_CREATED)
async def register_student_face(
    student_id: uuid.UUID = Form(...),
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.ADMIN, UserRole.TEACHER]))
):
    # Verify student exists
    result = await db.execute(select(Student).where(Student.id == student_id))
    student = result.scalars().first()
    if not student:
        raise EntityNotFoundException("Student", str(student_id))

    # Read image bytes
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if image is None or image.size == 0:
        raise FaceEngineException("Invalid image file uploaded")

    # Detect face in image
    faces = processor.detector.detect_faces(image)
    if not faces:
        raise FaceEngineException("No face detected in the uploaded image. Please ensure clear lighting and front facing pose.")

    x, y, w, h, conf = faces[0]
    face_crop = image[y:y+h, x:x+w]

    # Extract 512-d feature vector
    embedding = processor.recognizer.extract_embedding(face_crop)

    # Save embedding file
    emb_filename = f"{student.roll_number}_{uuid.uuid4().hex[:8]}.npy"
    emb_file_path = os.path.join(settings.EMBEDDINGS_DIR, emb_filename)
    np.save(emb_file_path, embedding)

    # Index embedding in FAISS Vector Store
    processor.vector_store.add_student_embedding(str(student.id), embedding)
    processor.vector_store.save_index()

    # Create DB record
    face_encoding = FaceEncoding(
        student_id=student.id,
        embedding_file_path=emb_file_path,
        model_version="ArcFace-ResNet50",
        is_active=True
    )
    db.add(face_encoding)
    await db.commit()

    return {
        "status": "success",
        "message": f"Face successfully registered for student roll {student.roll_number}",
        "student_id": str(student.id),
        "embedding_path": emb_file_path
    }
