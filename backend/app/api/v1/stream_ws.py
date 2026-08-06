from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.core.websocket_manager import ws_manager
from app.utils.logger import logger

router = APIRouter()


@router.websocket("/ws/stream/{classroom_id}")
async def websocket_classroom_stream(websocket: WebSocket, classroom_id: str):
    await ws_manager.connect(classroom_id, websocket)
    try:
        while True:
            # Keep connection alive and accept client control frames
            data = await websocket.receive_text()
            # Echo or process client heartbeats
            await websocket.send_json({"status": "ack", "received": data})
    except WebSocketDisconnect:
        ws_manager.disconnect(classroom_id, websocket)
    except Exception as e:
        logger.error(f"WebSocket error in classroom {classroom_id}: {e}")
        ws_manager.disconnect(classroom_id, websocket)
