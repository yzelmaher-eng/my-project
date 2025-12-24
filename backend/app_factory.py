"""
App Factory - Creates and configures FastAPI application
Separates app creation from startup logic
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app_lifespan import lifespan_handler
from app_middleware import setup_middleware
from app_routes import register_routes
from middleware.error_handler import setup_exception_handlers


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application
    
    Returns:
        Configured FastAPI app instance
    """
    
    # Create app with lifespan
    app = FastAPI(
        title="JARVIS AI Backend",
        description="Multi-Agent AI System with RAG, Memory, and Code Execution",
        version="2.5.0",
        lifespan=lifespan_handler,
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    # Setup CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "*"  # Allow all in development
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Setup custom middleware (logging, timing)
    setup_middleware(app)
    
    # Setup error handlers
    setup_exception_handlers(app)
    
    # Register all routes
    register_routes(app)
    
    return app