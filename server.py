from fastapi import FastAPI, WebSocket

app = FastAPI()

connections = []

@app.get("/")
def root():
    return {"status": "Nexa online 🚀"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connections.append(websocket)

    try:
        while True:
            data = await websocket.receive_text()

            for conn in connections:
                await conn.send_text(data)

    except:
        connections.remove(websocket)
