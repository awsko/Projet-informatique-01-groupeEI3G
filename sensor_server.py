import asyncio

import uvicorn
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from sensors import read_direction, read_jump

app = FastAPI()


@app.websocket("/ws")
async def websocket_sensors(websocket: WebSocket):
    await websocket.accept()

    previous_jump = False

    try:
        while True:
            direction = read_direction()
            button_pressed = read_jump()

            # Détecter uniquement un nouvel appui
            jump = button_pressed and not previous_jump
            previous_jump = button_pressed

            # Envoyer les commandes au jeu
            await websocket.send_json({
                "direction": direction,
                "jump": jump
            })

            await asyncio.sleep(0.05)

    except WebSocketDisconnect:
        print("Navigateur déconnecté")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
