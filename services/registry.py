import asyncio
from typing import Dict

class Registry:
    def __init__(self):
        # service_id -> {address, meta, healthy}
        self._services: Dict[str, Dict] = {}

    async def register(self, service_id: str, address: str, meta: dict):
        self._services[service_id] = {"address": address, "meta": meta, "healthy": True}
        return True

    async def deregister(self, service_id: str):
        if service_id in self._services:
            del self._services[service_id]
            return True
        return False

    def list_services(self):
        return self._services.copy()

    async def set_health(self, service_id: str, healthy: bool):
        if service_id in self._services:
            self._services[service_id]["healthy"] = healthy
            return True
        return False
