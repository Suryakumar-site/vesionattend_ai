import uuid
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ClassroomBase(BaseModel):
    room_number: str
    building: str
    capacity: int = 60
    camera_rtsp_url: Optional[str] = None
    is_active: bool = True


class ClassroomCreate(ClassroomBase):
    pass


class ClassroomUpdate(BaseModel):
    room_number: Optional[str] = None
    building: Optional[str] = None
    capacity: Optional[int] = None
    camera_rtsp_url: Optional[str] = None
    is_active: Optional[bool] = None


class ClassroomResponse(ClassroomBase):
    id: uuid.UUID
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
