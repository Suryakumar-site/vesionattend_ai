import uuid
from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from app.db.session import get_db
from app.models.user import User, UserRole
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentResponse
from app.api.deps import require_roles, get_current_user
from app.core.exceptions import DuplicateEntityException, EntityNotFoundException

router = APIRouter()


@router.get("/", response_model=List[StudentResponse])
async def list_students(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Student)
        .options(selectinload(Student.user))
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def create_student(
    student_in: StudentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.ADMIN, UserRole.TEACHER]))
):
    existing = await db.execute(select(Student).where(Student.roll_number == student_in.roll_number))
    if existing.scalars().first():
        raise DuplicateEntityException(f"Student with roll number '{student_in.roll_number}' already exists")

    new_student = Student(
        user_id=student_in.user_id,
        roll_number=student_in.roll_number,
        department=student_in.department,
        semester=student_in.semester,
        section=student_in.section
    )
    db.add(new_student)
    await db.commit()
    
    # Reload with user profile
    result = await db.execute(
        select(Student).options(selectinload(Student.user)).where(Student.id == new_student.id)
    )
    return result.scalars().first()


@router.get("/{student_id}", response_model=StudentResponse)
async def get_student(
    student_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(Student).options(selectinload(Student.user)).where(Student.id == student_id)
    )
    student = result.scalars().first()
    if not student:
        raise EntityNotFoundException("Student", str(student_id))
    return student
