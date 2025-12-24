"""
App Routes - Centralized route registration
Includes root and health endpoints
"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse
import time
import structlog

from api import chat, code, system, agents, memory, rag, tts, packages
from config import config, agent_manager, rag as rag_service
from utils.async_ollama import ollama_client
from api.plugins import router as plugins_router


logger = structlog.get_logger()


def register_routes(app: FastAPI):
    """
    Register all API routes
    Includes root and health endpoints
    """
    
    # ========================================
    # API ROUTES
    # ========================================
    app.include_router(chat.router, tags=["Chat"])
    app.include_router(memory.router, tags=["Memory"])
    app.include_router(rag.router, tags=["RAG"])
    app.include_router(tts.router, tags=["TTS"])
    app.include_router(code.router, tags=["Code"])
    app.include_router(packages.router, tags=["Packages"])
    app.include_router(system.router, tags=["System"])
    app.include_router(agents.router, tags=["Agents"])
    app.include_router(plugins_router)
    
    # ========================================
    # ROOT ENDPOINT
    # ========================================
    @app.get("/", tags=["System"])
    async def root():
        """Root endpoint - API information"""
        return {
            "status": "online",
            "name": "JARVIS AI Backend",
            "version": "2.5.0",
            "features": [
                "chat",
                "memory",
                "rag",
                "embeddings",
                "tts",
                "package-manager",
                "multi-agent-system",
                "code-execution"
            ],
            "architecture": "async-first",
            "docs": "/docs"
        }
    
    # ========================================
    # HEALTH CHECK
    # ========================================
    @app.get("/health", tags=["System"])
    async def health_check():
        """
        Comprehensive health check
        Returns status of all services
        """
        
        # Check Ollama
        ollama_status = await ollama_client.health_check()
        
        # Check RAG
        try:
            rag_count = rag_service.collection.count()
            rag_status = True
        except Exception:
            rag_count = 0
            rag_status = False
        
        # Check Agents
        try:
            agent_count = len(agent_manager.agents)
            agents_status = True
        except Exception:
            agent_count = 0
            agents_status = False
        
        # Overall health
        overall_healthy = ollama_status and rag_status and agents_status
        
        health_data = {
            "status": "healthy" if overall_healthy else "degraded",
            "timestamp": time.time(),
            "services": {
                "ollama": {
                    "status": "up" if ollama_status else "down",
                    "url": ollama_client.base_url
                },
                "rag": {
                    "status": "up" if rag_status else "down",
                    "messages": rag_count
                },
                "agents": {
                    "status": "up" if agents_status else "down",
                    "count": agent_count
                }
            }
        }
        
        return JSONResponse(
            content=health_data,
            status_code=200 if overall_healthy else 503
        )