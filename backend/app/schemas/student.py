import uuid
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.schemas.user import UserResponse


class StudentBase(BaseModel):
    roll_number: str
    department: str
    semester: int = 1
    section: str = "A"


class StudentCreate(StudentBase):
    user_id: uuid.UUID


class StudentUpdate(BaseModel):
    department: Optional[str] = None
    semester: Optional[int] = None
    section: Optional[str] = None


class StudentResponse(StudentBase):
    id: uuid.UUID
    user_id: uuid.UUID
    user: Optional[UserResponse] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
