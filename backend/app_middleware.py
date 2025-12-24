"""
App Middleware - Request logging and timing
Minimal overhead, only logs important requests
"""

from fastapi import FastAPI, Request
import structlog
import time

logger = structlog.get_logger()

# Paths to skip logging (too noisy)
SKIP_PATHS = {"/health", "/docs", "/openapi.json", "/redoc"}


def setup_middleware(app: FastAPI):
    """Setup custom middleware for the app"""
    
    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        """
        Log requests with timing information
        Skips health checks and docs to reduce noise
        """
        
        # Skip logging for noisy endpoints
        if request.url.path in SKIP_PATHS:
            return await call_next(request)
        
        # Log important requests only
        start_time = time.time()
        
        # Only log chat, code, and agent requests
        should_log = any(
            request.url.path.startswith(prefix) 
            for prefix in ["/api/chat", "/api/code", "/api/agents"]
        )
        
        if should_log:
            logger.info(
                "request_started",
                method=request.method,
                path=request.url.path
            )
        
        # Process request
        response = await call_next(request)
        
        # Add timing header
        elapsed = (time.time() - start_time) * 1000
        response.headers["X-Process-Time"] = f"{elapsed:.2f}ms"
        
        if should_log:
            logger.info(
                "request_completed",
                path=request.url.path,
                status=response.status_code,
                duration_ms=round(elapsed, 2)
            )
        
        return response