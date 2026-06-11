from __future__ import annotations

import json
from dataclasses import dataclass

import redis

from sentinelai.core.config import Settings, get_settings


@dataclass
class CacheEntry:
    key: str
    value: dict
    ttl_seconds: int = 3600


class CacheService:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()
        self._fallback_store: dict[str, str] = {}
        try:
            self.client = redis.from_url(self.settings.redis_url, decode_responses=True)
            self.client.ping()
        except Exception:  # pragma: no cover - optional runtime dependency
            self.client = None

    def get(self, key: str) -> dict | None:
        if self.client is None:
            payload = self._fallback_store.get(key)
        else:
            payload = self.client.get(key)
        return json.loads(payload) if payload else None

    def set(self, entry: CacheEntry) -> None:
        payload = json.dumps(entry.value)
        if self.client is None:
            self._fallback_store[entry.key] = payload
            return
        self.client.set(entry.key, payload, ex=entry.ttl_seconds)
