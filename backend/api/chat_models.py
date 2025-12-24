"""
Chat Request/Response Models
Pydantic models for API contracts
"""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class ChatRequest(BaseModel):
    """Chat request model"""
    message: str
    model: str = "qwen2.5-coder:1.5b-cloud"
    prompt_style: str = "default"
    conversation_id: str = "default"
    use_rag: bool = True
    enable_tools: bool = True  # ✅ CHANGED: Enable tools by default!
    enable_reasoning: bool = True
    max_tool_iterations: int = 5


class ChatResponse(BaseModel):
    """Chat response model"""
    response: str
    model: str
    is_memory_command: bool = False
    rag_used: bool = False
    rag_sources: int = 0
    response_time_ms: Optional[float] = None
    tool_calls: Optional[List[Dict[str, Any]]] = None
    tool_iterations: Optional[int] = 0
    reasoning: Optional[str] = None
    has_reasoning: bool = False