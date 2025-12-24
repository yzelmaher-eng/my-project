"""
TTS Module - Text-to-Speech system

All TTS-related functionality:
- Voice synthesis
- Audio generation
- Voice management
"""

try:
    from .manager import TTSManager
except ImportError:
    pass

__all__ = [
    "TTSManager",
]