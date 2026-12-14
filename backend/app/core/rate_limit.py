"""Simple in-memory sliding-window rate limiter for AI endpoints."""

import time
from collections import defaultdict, deque
from threading import Lock
from fastapi import HTTPException, Request, status

from app.core.config import get_settings


class SlidingWindowRateLimiter:
    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)
        self._lock = Lock()

    def check(self, key: str, limit: int, window_seconds: int = 60) -> None:
        now = time.monotonic()
        cutoff = now - window_seconds
        with self._lock:
            q = self._hits[key]
            while q and q[0] < cutoff:
                q.popleft()
            if len(q) >= limit:
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="AI rate limit exceeded. Please wait a moment before sending another request.",
                )
            q.append(now)


ai_rate_limiter = SlidingWindowRateLimiter()


def enforce_ai_rate_limit(request: Request, user_id: int | None = None) -> None:
    settings = get_settings()
    client_host = request.client.host if request.client else "unknown"
    key = f"user:{user_id}" if user_id is not None else f"ip:{client_host}"
    ai_rate_limiter.check(key=key, limit=settings.AI_RATE_LIMIT_PER_MINUTE, window_seconds=60)
