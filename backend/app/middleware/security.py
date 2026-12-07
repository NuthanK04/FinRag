import hmac
from app.core.config import settings
import time
import uuid
from collections import deque

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


class SecurityMiddleware(BaseHTTPMiddleware):

    MAX_BODY_SIZE = 65536
    RATE_LIMIT = 10
    WINDOW_SECONDS = 60

    def __init__(self, app):
        super().__init__(app)
        self.requests = deque()

    async def dispatch(self, request: Request, call_next):
        request_id = str(uuid.uuid4())

        if (
            settings.FINRAG_REQUIRE_API_KEY
            and request.url.path.startswith("/api/")
        ):
            supplied_key = request.headers.get(
                "X-FinRAG-API-Key", ""
            )

            expected_key = settings.FINRAG_API_KEY

            if not expected_key:
                return JSONResponse(
                    status_code=503,
                    content={"detail": "API authentication unavailable"}
                )

            if not hmac.compare_digest(
                supplied_key.encode("utf-8"),
                expected_key.encode("utf-8")
            ):
                return JSONResponse(
                    status_code=401,
                    content={"detail": "Unauthorized API request"}
                )


        if request.method == "POST":
            body = await request.body()

            if len(body) > self.MAX_BODY_SIZE:
                return JSONResponse(
                    status_code=413,
                    content={"detail": "Request payload too large"},
                )

        if request.method == "POST" and request.url.path in (
            "/api/v1/agent/ask",
            "/api/v1/rag/ask",
            "/api/v1/chat",
        ):
            now = time.monotonic()

            while self.requests and now - self.requests[0] >= self.WINDOW_SECONDS:
                self.requests.popleft()

            if len(self.requests) >= self.RATE_LIMIT:
                return JSONResponse(
                    status_code=429,
                    content={"detail": "AI request limit reached. Try again shortly."},
                    headers={"Retry-After": "60"},
                )

            self.requests.append(now)

        started = time.perf_counter()

        response = await call_next(request)

        response.headers["X-Request-ID"] = request_id
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["X-Process-Time"] = str(
            round(time.perf_counter() - started, 4)
        )

        return response
