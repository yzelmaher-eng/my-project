"""
Data models and schemas for JARVIS AI
"""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime


class Message(BaseModel):
    """Chat message model"""
    role: str
    content: str
    timestamp: Optional[datetime] = None


class AgentConfig(BaseModel):
    """Agent configuration model"""
    agent_id: str
    name: str
    system_prompt: Optional[str] = None
    model: str = "claude-sonnet-4-20250514"
    created_at: Optional[datetime] = None


class MemoryEntry(BaseModel):
    """Memory entry model"""
    key: str
    value: Any
    timestamp: datetime
    metadata: Optional[Dict[str, Any]] = None


class CodeExecutionRequest(BaseModel):
    """Code execution request model"""
    code: str
    language: str = "python"
    timeout: int = 30


class CodeExecutionResult(BaseModel):
    """Code execution result model"""
    success: bool
    output: Optional[str] = None
    error: Optional[str] = None
    execution_time: Optional[float] = None


class TTSRequest(BaseModel):
    """Text-to-speech request model"""
    text: str
    voice: str = "en_US-lessac-medium"


class RAGQuery(BaseModel):
    """RAG query model"""
    query: str
    top_k: int = 5
    threshold: Optional[float] = None
