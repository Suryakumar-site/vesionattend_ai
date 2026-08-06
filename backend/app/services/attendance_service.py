import uuid
from datetime import datetime, date, time, timezone
from typing import Optional, List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from app.models.schedule import Schedule
from app.models.attendance import AttendanceSession, AttendanceLog, SessionStatus, AttendanceStatus
from app.models.student import Student
from app.utils.logger import logger


class AttendanceService:
    @staticmethod
    async def get_or_create_active_session(
        db: AsyncSession, classroom_id: uuid.UUID
    ) -> Optional[AttendanceSession]:
        """
        Looks up current day and time to find an active scheduled class in the given classroom.
        """
        now = datetime.now(timezone.utc)
        current_day = now.weekday()  # 0=Monday, 6=Sunday
        current_time = now.time()
        current_date = now.date()

        # Find schedule for this classroom at current day/time
        result = await db.execute(
            select(Schedule).where(
                Schedule.classroom_id == classroom_id,
                Schedule.day_of_week == current_day,
                Schedule.start_time <= current_time,
                Schedule.end_time >= current_time
            )
        )
        schedule = result.scalars().first()
        if not schedule:
            return None

        # Check if session exists for today
        sess_result = await db.execute(
            select(AttendanceSession).where(
                AttendanceSession.schedule_id == schedule.id,
                AttendanceSession.session_date == current_date
            )
        )
        session = sess_result.scalars().first()

        if not session:
            session = AttendanceSession(
                schedule_id=schedule.id,
                session_date=current_date,
                status=SessionStatus.IN_PROGRESS,
                started_at=now
            )
            db.add(session)
            await db.commit()
            await db.refresh(session)

        return session

    @staticmethod
    async def record_detection(
        db: AsyncSession,
        session_id: uuid.UUID,
        student_id: uuid.UUID,
        confidence_score: float,
        liveness_score: float,
        snapshot_path: Optional[str] = None
    ) -> AttendanceLog:
        """
        Records or updates a student's attendance log for a session.
        If marked within first 15 mins -> PRESENT, else -> LATE.
        """
        now = datetime.now(timezone.utc)

        # Check existing log
        result = await db.execute(
            select(AttendanceLog).where(
                AttendanceLog.session_id == session_id,
                AttendanceLog.student_id == student_id
            )
        )
        existing_log = result.scalars().first()

        if existing_log:
            # Update scores if higher confidence
            if confidence_score > existing_log.confidence_score:
                existing_log.confidence_score = confidence_score
                existing_log.liveness_score = liveness_score
                if snapshot_path:
                    existing_log.snapshot_path = snapshot_path
                await db.commit()
                await db.refresh(existing_log)
            return existing_log

        # Determine Present vs Late status
        sess_result = await db.execute(
            select(AttendanceSession).where(AttendanceSession.id == session_id)
        )
        session = sess_result.scalars().first()

        status = AttendanceStatus.PRESENT
        if session and session.started_at:
            delta_mins = (now - session.started_at).total_seconds() / 60.0
            if delta_mins > 15.0:
                status = AttendanceStatus.LATE

        new_log = AttendanceLog(
            session_id=session_id,
            student_id=student_id,
            timestamp=now,
            status=status,
            confidence_score=confidence_score,
            liveness_score=liveness_score,
            snapshot_path=snapshot_path
        )
        db.add(new_log)
        await db.commit()
        await db.refresh(new_log)
        logger.info(f"Attendance recorded: Student {student_id} marked {status.value} in session {session_id}")
        return new_log
