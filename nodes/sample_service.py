import asyncio
import websockets
import json
from agents.agent_base import AgentBase

async def run_service(host="localhost", port=9001):
    agent = AgentBase("sample-service")
    address = f"ws://{host}:{port}"
    # register once
    await agent.register(address)

    async def handler(ws, path):
        async for msg in ws:
            data = json.loads(msg)
            if data.get("op") == "echo":
                await ws.send(json.dumps({"op":"echo_resp","payload": data.get("payload")}))

    async with websockets.serve(handler, host, port):
        print(f"Sample service listening on {address}")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(run_service())