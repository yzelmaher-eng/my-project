"""
App Lifespan - Handles startup and shutdown events
Manages service initialization and cleanup
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
import structlog

from config import config, agent_manager, rag
from utils.async_ollama import ollama_client
from services.plugins import plugin_registry  # 🔥 NEW - Import plugin registry

logger = structlog.get_logger()


@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    """
    Manage application lifecycle
    
    Startup:
        - Check Ollama connectivity
        - Verify RAG system
        - Load agents
        - Initialize plugins  🔥 NEW
    
    Shutdown:
        - Save agent state
        - Cleanup resources
        - Cleanup plugins  🔥 NEW
    """
    
    # ========================================
    # STARTUP
    # ========================================
    try:
        # Check Ollama
        ollama_healthy = await ollama_client.health_check()
        if not ollama_healthy:
            logger.warning("ollama_not_reachable")
        else:
            logger.info("ollama_connected")
        
        # 🔥 NEW: Initialize plugin system
        await plugin_registry.initialize()
        plugins_info = plugin_registry.get_plugins_info()
        logger.info(
            "plugins_initialized",
            count=len(plugins_info),
            plugins=[p["name"] for p in plugins_info]
        )
        
        # Log system status
        logger.info(
            "system_ready",
            rag_messages=rag.collection.count(),
            agents=len(agent_manager.agents),
            plugins=len(plugins_info)  # 🔥 NEW
        )
    
    except Exception as e:
        logger.error("startup_failed", error=str(e))
    
    # Application runs here
    yield
    
    # ========================================
    # SHUTDOWN
    # ========================================
    try:
        # Save agent state
        agent_manager._save_agents()
        
        # 🔥 NEW: Cleanup plugins
        await plugin_registry.cleanup()
        
        logger.info("shutdown_complete")
    
    except Exception as e:
        logger.error("shutdown_failed", error=str(e))