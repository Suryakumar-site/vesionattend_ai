# VisionAttend AI - Smart Classroom Attendance System

![License](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/Python-3.11+-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111.0-009688.svg)
![React](https://img.shields.io/badge/React-18-61DAFB.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.9-red.svg)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-orange.svg)

**VisionAttend AI** is a production-grade smart classroom attendance tracking system powered by real-time computer vision, multi-face detection, deep feature embeddings (ArcFace), anti-spoofing liveness verification, and automated timetable correlation.

---

## 🌟 Key Features

- **Multi-Face Real-Time Detection**: Detects multiple faces in dense classroom environments using YOLO / OpenCV DNN.
- **512-d Feature Embedding Recognition**: ArcFace feature extraction indexed into **FAISS** for sub-5ms vector similarity matching.
- **Anti-Spoofing & Liveness Protection**: High-frequency texture and color analysis preventing photo printout, phone screen, or video playback attacks.
- **Automated Timetable Correlation**: Automatically maps active RTSP camera streams to scheduled classes (marks *Present* or *Late* based on a 15-minute threshold).
- **Interactive Modern React Dashboard**: Glassmorphism UI with live annotated video feed, bounding box HUD canvas, real-time verification alerts, student registry, and exportable reports.
- **RBAC Authentication**: JWT-secured endpoints supporting Super Admin, Teacher, and Student roles.

---

## 🏗 System Architecture

```
[ Classroom RTSP / Webcams ] ──► [ AI Stream Processor (YOLO + Liveness) ]
                                          │
                                          ▼
                             [ ArcFace 512-d Feature Extractor ]
                                          │
                                          ▼
                             [ FAISS Vector Similarity Engine ]
                                          │
                                          ▼
                             [ Timetable & Attendance Logic Engine ]
                                          │
                   ┌──────────────────────┴──────────────────────┐
                   ▼                                             ▼
        [ PostgreSQL / SQLite DB ]                     [ WebSocket Live HUD ]
```

---

## 🚀 Quick Start Guide

### Prerequisites
- **Python**: `3.11` or higher
- **Node.js**: `18.x` or higher
- **Docker Compose** (Optional for containerized deployment)

### 1. Backend Setup

```bash
# Clone and navigate to repository
cd visionattend-ai

# Create and activate virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Run Database Migrations & Initializer (creates admin@visionattend.ai)
python backend/app/db/init_db.py

# Start Backend FastAPI Server
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```
- Interactive API Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)
- Health Check: [http://localhost:8000/health](http://localhost:8000/health)

### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start Vite Development Server
npm run dev
```
- Web Application UI: [http://localhost:5173](http://localhost:5173)

---

## 🔐 Default Credentials

| Role | Email | Password |
| :--- | :--- | :--- |
| **Super Admin** | `admin@visionattend.ai` | `Admin@123456` |

---

## 🐳 Docker Deployment

```bash
docker-compose up --build -d
```

---

## 📄 License
This project is licensed under the MIT License.
