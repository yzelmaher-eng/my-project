"""
TTS (Text-to-Speech) API Routes
Handles voice generation using Piper TTS
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from config import tts

router = APIRouter()

# ============================================
# REQUEST MODELS
# ============================================
class TTSRequest(BaseModel):
    text: str
    voice: str = "en_US-lessac-medium"

# ============================================
# TTS ENDPOINTS
# ============================================
@router.post("/api/tts")
async def text_to_speech(request: TTSRequest):
    """
    Convert text to speech using Piper TTS
    Returns audio file for streaming
    """
    try:
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        # Generate speech
        audio_path = tts.generate_speech(request.text)
        
        # Return audio file without Content-Disposition header (prevents download)
        return FileResponse(
            audio_path,
            media_type="audio/wav",
            headers={
                "Accept-Ranges": "bytes",
                "Cache-Control": "no-cache"
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"TTS Error: {str(e)}")

@router.get("/api/tts/voices")
async def list_voices():
    """List available TTS voices"""
    return {
        "voices": [
            {"id": "en_US-lessac-medium", "name": "English (US) - Lessac Medium", "language": "en-US"},
            {"id": "en_US-lessac-high", "name": "English (US) - Lessac High", "language": "en-US"},
            {"id": "en_GB-alan-medium", "name": "English (GB) - Alan Medium", "language": "en-GB"},
        ],
        "current": tts.voice
    }