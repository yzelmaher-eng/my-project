"""
System Information API Routes
Handles health checks, model listing, and prompt management
"""

from fastapi import APIRouter, HTTPException
import ollama
from config import config, rag

router = APIRouter()

# ============================================
# SYSTEM ENDPOINTS
# ============================================
@router.get("/api/prompts")
async def list_prompts():
    """Return available system prompt styles"""
    try:
        prompts = {}
        for key, value in config["system_prompts"].items():
            prompts[key] = value["name"]
        return {"prompts": prompts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Config Error: {str(e)}")

@router.get("/api/models")
async def list_models():
    """Return installed Ollama models"""
    try:
        model_list = ollama.list()
        models = []
        if "models" in model_list:
            for model in model_list["models"]:
                if "model" in model:
                    models.append(model["model"])
        return {"models": models}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model Fetch Error: {str(e)}")

@router.get("/api/health")
async def health_check():
    """Check if Ollama is running and RAG is initialized"""
    try:
        models = ollama.list()
        rag_stats = rag.get_all_stats()
        
        return {
            "status": "healthy",
            "ollama": "connected",
            "models_available": len(models.get("models", [])),
            "rag_messages": rag_stats["total_messages"],
            "rag_status": "active",
            "tts_status": "active",
            "package_manager": "active"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "ollama": "disconnected",
            "error": str(e)
        }