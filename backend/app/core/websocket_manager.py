import json
from typing import Dict, List
from fastapi import WebSocket
from app.utils.logger import logger


class WebSocketManager:
    def __init__(self):
        # Maps classroom_id -> List of active WebSockets
        self.active_connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, classroom_id: str, websocket: WebSocket):
        await websocket.accept()
        if classroom_id not in self.active_connections:
            self.active_connections[classroom_id] = []
        self.active_connections[classroom_id].append(websocket)
        logger.info(f"WebSocket client connected to classroom stream: {classroom_id}")

    def disconnect(self, classroom_id: str, websocket: WebSocket):
        if classroom_id in self.active_connections:
            if websocket in self.active_connections[classroom_id]:
                self.active_connections[classroom_id].remove(websocket)
            if not self.active_connections[classroom_id]:
                del self.active_connections[classroom_id]
        logger.info(f"WebSocket client disconnected from classroom stream: {classroom_id}")

    async def broadcast_to_classroom(self, classroom_id: str, message: dict):
        if classroom_id in self.active_connections:
            disconnected = []
            for connection in self.active_connections[classroom_id]:
                try:
                    await connection.send_json(message)
                except Exception:
                    disconnected.append(connection)
            for conn in disconnected:
                self.disconnect(classroom_id, conn)


ws_manager = WebSocketManager()
