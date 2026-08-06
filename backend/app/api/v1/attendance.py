import uuid
from typing import List
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from app.db.session import get_db
from app.models.user import User, UserRole
from app.models.attendance import AttendanceSession, AttendanceLog, SessionStatus, AttendanceStatus
from app.schemas.attendance import AttendanceSessionResponse, AttendanceLogResponse
from app.api.deps import require_roles, get_current_user
from app.core.exceptions import EntityNotFoundException

router = APIRouter()


@router.get("/sessions", response_model=List[AttendanceSessionResponse])
async def list_attendance_sessions(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = await db.execute(
        select(AttendanceSession)
        .options(selectinload(AttendanceSession.logs).selectinload(AttendanceLog.student).selectinload(User.student_profile))
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()


@router.put("/logs/{log_id}/override", response_model=AttendanceLogResponse)
async def override_attendance_status(
    log_id: uuid.UUID,
    new_status: AttendanceStatus,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.ADMIN, UserRole.TEACHER]))
):
    result = await db.execute(select(AttendanceLog).where(AttendanceLog.id == log_id))
    log = result.scalars().first()
    if not log:
        raise EntityNotFoundException("AttendanceLog", str(log_id))

    log.status = new_status
    log.verified_by = current_user.id
    await db.commit()
    await db.refresh(log)
    return log
