from __future__ import annotations

import json

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from copilot import graph
from copilot.auth import User, current_user

router = APIRouter()


class StreamRequest(BaseModel):
    thread_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=4000)


@router.post("/chat/stream")
def chat_stream(req: StreamRequest, user: User = Depends(current_user)) -> StreamingResponse:
    thread = f"{user.username}:{req.thread_id}"

    def events():
        for event in graph.chat_stream(thread, req.message):
            yield f"data: {json.dumps(event)}\n\n"

    return StreamingResponse(events(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})
