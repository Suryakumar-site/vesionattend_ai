import uuid
from typing import Optional, List
from datetime import date, datetime
from pydantic import BaseModel, ConfigDict
from app.models.attendance import SessionStatus, AttendanceStatus
from app.schemas.student import StudentResponse


class AttendanceLogBase(BaseModel):
    status: AttendanceStatus
    confidence_score: float = 0.0
    liveness_score: float = 0.0
    snapshot_path: Optional[str] = None


class AttendanceLogCreate(AttendanceLogBase):
    session_id: uuid.UUID
    student_id: uuid.UUID
    timestamp: datetime


class AttendanceLogResponse(AttendanceLogBase):
    id: uuid.UUID
    session_id: uuid.UUID
    student_id: uuid.UUID
    student: Optional[StudentResponse] = None
    timestamp: datetime
    verified_by: Optional[uuid.UUID] = None

    model_config = ConfigDict(from_attributes=True)


class AttendanceSessionBase(BaseModel):
    schedule_id: uuid.UUID
    session_date: date
    status: SessionStatus = SessionStatus.SCHEDULED


class AttendanceSessionCreate(AttendanceSessionBase):
    pass


class AttendanceSessionResponse(AttendanceSessionBase):
    id: uuid.UUID
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None
    logs: List[AttendanceLogResponse] = []

    model_config = ConfigDict(from_attributes=True)
