import asyncio
import websockets
import os

rooms = {}

async def handler(websocket):
    room = await websocket.recv()

    if room not in rooms:
        rooms[room] = [websocket]
    else:
        rooms[room].append(websocket)

        if len(rooms[room]) == 2:
            ws1, ws2 = rooms[room]

            async def relay(ws_from, ws_to):
                try:
                    async for message in ws_from:
                        await ws_to.send(message)
                except:
                    pass

            await asyncio.gather(
                relay(ws1, ws2),
                relay(ws2, ws1)
            )

port = int(os.environ.get("PORT", 10000))
start_server = websockets.serve(handler, "0.0.0.0", port)

asyncio.get_event_loop().run_until_complete(start_server)
asyncio.get_event_loop().run_forever()
