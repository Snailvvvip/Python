from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio
import json
import time
import uvicorn

app = FastAPI()


async def event_stream():
    """SSE事件流生成器"""
    # 1.发送默认消息 触发 onmessage
    yield f"data: 这是默认消息\n\n"
    await asyncio.sleep(1)
    # 2.发送自定义事件 update 触发 addEventListener('update')
    data = {"message": "数据已经更新", "timestamp": time.time()}
    yield f"event: update\ndata: {json.dumps(data)}\n\n"
    await asyncio.sleep(1)
    # 3.再次发送一个默认消息
    yield f"data: 又一条默认消息\n\n"
    await asyncio.sleep(1)
    # 4.再发送另一个自定义事件
    yield f"event: ping\ndata: ping at{time.time()}\n\n"


@app.get("/events")
async def sse_endpoint():
    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"},
    )


uvicorn.run(app, host="127.0.0.1", port=8000)
