import uuid
from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.session import get_db
from app.models.user import User, UserRole
from app.models.classroom import Classroom
from app.schemas.classroom import ClassroomCreate, ClassroomResponse, ClassroomUpdate
from app.api.deps import require_roles, get_current_user
from app.core.exceptions import DuplicateEntityException, EntityNotFoundException

router = APIRouter()


@router.get("/", response_model=List[ClassroomResponse])
async def list_classrooms(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(select(Classroom).offset(skip).limit(limit))
    return result.scalars().all()


@router.post("/", response_model=ClassroomResponse, status_code=status.HTTP_201_CREATED)
async def create_classroom(
    classroom_in: ClassroomCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.ADMIN]))
):
    existing = await db.execute(select(Classroom).where(Classroom.room_number == classroom_in.room_number))
    if existing.scalars().first():
        raise DuplicateEntityException(f"Classroom with room number '{classroom_in.room_number}' already exists")

    new_classroom = Classroom(
        room_number=classroom_in.room_number,
        building=classroom_in.building,
        capacity=classroom_in.capacity,
        camera_rtsp_url=classroom_in.camera_rtsp_url,
        is_active=classroom_in.is_active
    )
    db.add(new_classroom)
    await db.commit()
    await db.refresh(new_classroom)
    return new_classroom


@router.get("/{classroom_id}", response_model=ClassroomResponse)
async def get_classroom(
    classroom_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(select(Classroom).where(Classroom.id == classroom_id))
    classroom = result.scalars().first()
    if not classroom:
        raise EntityNotFoundException("Classroom", str(classroom_id))
    return classroom
