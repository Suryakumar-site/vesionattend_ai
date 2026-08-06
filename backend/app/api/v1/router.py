from fastapi import APIRouter
from app.api.v1 import auth, users, students, classrooms, attendance, face_engine, stream_ws

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(students.router, prefix="/students", tags=["Students"])
api_router.include_router(classrooms.router, prefix="/classrooms", tags=["Classrooms"])
api_router.include_router(attendance.router, prefix="/attendance", tags=["Attendance"])
api_router.include_router(face_engine.router, prefix="/face-engine", tags=["Face Engine"])
api_router.include_router(stream_ws.router, tags=["Live Streaming"])
