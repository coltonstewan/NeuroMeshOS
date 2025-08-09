import asyncio
import websockets
import json
import uuid

class AgentBase:
    def __init__(self, name, gateway_addr="ws://localhost:8765"):
        self.name = name
        self.id = f"{name}-{uuid.uuid4().hex[:6]}"
        self.gateway = gateway_addr
        self.meta = {"role":"agent"}

    async def register(self, address):
        async with websockets.connect(self.gateway) as ws:
            await ws.send(json.dumps({"op":"register","id":self.id,"address":address,"meta":self.meta}))
            resp = await ws.recv()
            return resp

    async def heartbeat(self, period=5):
        while True:
            try:
                async with websockets.connect(self.gateway) as ws:
                    await ws.send(json.dumps({"op":"health","id":self.id,"healthy":True}))
                    await ws.recv()
            except:
                pass
            await asyncio.sleep(period)
