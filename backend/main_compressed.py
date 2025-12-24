from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import ollama
import json
import subprocess
import sys
from services.memory_manager import MemoryManager, ConversationManager
from services.rag_engine import RAGEngine
from services.code_executor import CodeExecutor
from services.tts_manager import TTSManager
app = FastAPI(title="JARVIS AI Backend")
def load_config():
    return {
        "status": "JARVIS Backend Online",
        "version": "2.2",
        "features": ["chat", "memory", "rag", "embeddings", "tts", "package-manager"]
    }
@app.post("/api/tts")
async def text_to_speech(request: TTSRequest):
    try:
        if not request.text or not request.text.strip():
            raise HTTPException(...)
        audio_path = tts.generate_speech(request.text)
        return FileResponse(
            audio_path,
            media_type="audio/wav",
            headers={
                "Accept-Ranges": "bytes",
                "Cache-Control": "no-cache"
            }
        )
    except Exception as e:
        raise HTTPException(...)
@app.get("/api/tts/voices")
async def list_voices():
    return memory.get_memory_summary()
@app.delete("/api/memory")
async def clear_memory():
    overall_stats = rag.get_all_stats()
    default_conv_stats = rag.get_conversation_summary("default")
    return {
        "overall": overall_stats,
        "current_conversation": default_conv_stats
    }
@app.post("/api/rag/search")
async def search_rag(query: str, n_results: int = 5):
    deleted_count = rag.clear_conversation(conversation_id)
    return {"conversation_id": conversation_id, "deleted_messages": deleted_count}
@app.delete("/api/rag/all")
async def clear_all_rag():
    try:
        prompts = {}
        for key, value in config["system_prompts"].items():
            prompts[key] = value["name"]
        return {"prompts": prompts}
    except Exception as e:
        raise HTTPException(...)
@app.get("/api/models")
async def list_models():
    Main chat endpoint with full context:
    - Personal memory (remember# commands)
    - Recent conversation (last 20 messages)
    - RAG context (relevant past conversations)
    Execute code with self-healing
    Request: {"prompt": "user's code request"}
    Execute code directly (no Ollama)
    Request: {"code": "python code to run"}
    try:
        package = request.package.strip()
        if not package:
            raise HTTPException(...)
        if any(char in package for char in [';', '&', '|', '`', '$', '(', ')', '<', '>']):
            raise HTTPException(...)
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'install', package],
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout
        )
        if result.returncode == 0:
            version_result = subprocess.run(
                [sys.executable, '-m', 'pip', 'show', package.split('==')[0]],
                capture_output=True,
                text=True,
                timeout=30
            )
            version = 'unknown'
            if version_result.returncode == 0:
                for line in version_result.stdout.split('\n'):
                    if line.startswith('Version:'):
                        version = line.split(':', 1)[1].strip()
                        break
            return {
                'success': True,
                'output': result.stdout,
                'package': package,
                'version': version
            }
        else:
            return {
                'success': False,
                'error': result.stderr or result.stdout,
                'package': package
            }
    except subprocess.TimeoutExpired:
        raise HTTPException(...)
    except Exception as e:
        raise HTTPException(...)
@app.get('/api/list-packages')
async def list_packages():
    try:
        package = request.package.strip()
        if not package:
            raise HTTPException(...)
        if any(char in package for char in [';', '&', '|', '`', '$', '(', ')', '<', '>']):
            raise HTTPException(...)
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'uninstall', '-y', package],
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            return {
                'success': True,
                'output': result.stdout,
                'package': package
            }
        else:
            return {
                'success': False,
                'error': result.stderr or result.stdout,
                'package': package
            }
    except subprocess.TimeoutExpired:
        raise HTTPException(...)
    except Exception as e:
        raise HTTPException(...)
@app.get('/api/package-info/{package_name}')
async def get_package_info(package_name: str):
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
if __name__ == "__main__":
    import uvicorn
    print(...)
    print(...)
    print(...)
    print(...)
    print(...)
    print(...)
    print(...)
    print(...)
    print(...)
    print(...)
    print(...)
    uvicorn.run(app, host="0.0.0.0", port=8000)