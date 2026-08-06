import uuid
from typing import List, Optional
from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base, GUID


class Student(Base):
    __tablename__ = "students"

    user_id: Mapped[uuid.UUID] = mapped_column(GUID(), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    roll_number: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    department: Mapped[str] = mapped_column(String(100), nullable=False)
    semester: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    section: Mapped[str] = mapped_column(String(10), nullable=False, default="A")

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="student_profile")
    face_encodings: Mapped[List["FaceEncoding"]] = relationship("FaceEncoding", back_populates="student", cascade="all, delete-orphan")
    attendance_logs: Mapped[List["AttendanceLog"]] = relationship("AttendanceLog", back_populates="student", cascade="all, delete-orphan")
