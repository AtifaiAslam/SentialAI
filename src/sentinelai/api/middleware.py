from __future__ import annotations

from collections import defaultdict, deque
from time import time

from fastapi import Request, Response, status
from starlette.middleware.base import BaseHTTPMiddleware

from sentinelai.core.config import get_settings
from sentinelai.monitoring.observability import measure, record_error


class RequestMetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        endpoint = request.url.path
        tracker = measure(endpoint)
        try:
            response = await call_next(request)
            tracker(str(response.status_code))
            return response
        except Exception:
            record_error(endpoint)
            raise


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app) -> None:
        super().__init__(app)
        self.settings = get_settings()
        self.window_seconds = 60
        self.requests_by_client: dict[str, deque[float]] = defaultdict(deque)

    async def dispatch(self, request: Request, call_next):
        client = request.headers.get("x-forwarded-for") or (request.client.host if request.client else "unknown")
        bucket = self.requests_by_client[client]
        now = time()
        while bucket and now - bucket[0] > self.window_seconds:
            bucket.popleft()
        if len(bucket) >= self.settings.rate_limit_per_minute:
            return Response(status_code=status.HTTP_429_TOO_MANY_REQUESTS, content="Rate limit exceeded")
        bucket.append(now)
        return await call_next(request)
