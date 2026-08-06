import uuid
from typing import List
from datetime import time
from sqlalchemy import Integer, Time, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base, GUID


class Schedule(Base):
    __tablename__ = "schedules"

    course_id: Mapped[uuid.UUID] = mapped_column(GUID(), ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)
    classroom_id: Mapped[uuid.UUID] = mapped_column(GUID(), ForeignKey("classrooms.id", ondelete="CASCADE"), nullable=False)
    teacher_id: Mapped[uuid.UUID] = mapped_column(GUID(), ForeignKey("teachers.id", ondelete="CASCADE"), nullable=False)
    day_of_week: Mapped[int] = mapped_column(Integer, nullable=False)  # 0 = Monday, 6 = Sunday
    start_time: Mapped[time] = mapped_column(Time, nullable=False)
    end_time: Mapped[time] = mapped_column(Time, nullable=False)

    # Relationships
    course: Mapped["Course"] = relationship("Course", back_populates="schedules")
    classroom: Mapped["Classroom"] = relationship("Classroom", back_populates="schedules")
    teacher: Mapped["Teacher"] = relationship("Teacher", back_populates="schedules")
    attendance_sessions: Mapped[List["AttendanceSession"]] = relationship("AttendanceSession", back_populates="schedule", cascade="all, delete-orphan")
