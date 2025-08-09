import asyncio
import websockets
import json
from services.registry import Registry

registry = Registry()

async def handler(ws, path):
    async for msg in ws:
        try:
            data = json.loads(msg)
            op = data.get("op")
            if op == "register":
                await registry.register(data["id"], data["address"], data.get("meta", {}))
                await ws.send(json.dumps({"status":"ok","op":"register"}))
            elif op == "list":
                await ws.send(json.dumps({"status":"ok","services": registry.list_services()}))
            elif op == "health":
                await registry.set_health(data["id"], data.get("healthy", True))
                await ws.send(json.dumps({"status":"ok","op":"health"}))
            else:
                await ws.send(json.dumps({"status":"error","error":"unknown_op"}))
        except Exception as e:
            await ws.send(json.dumps({"status":"error","error": str(e)}))

async def main(host="localhost", port=8765):
    print(f"Starting Gateway at ws://{host}:{port}")
    async with websockets.serve(handler, host, port):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
