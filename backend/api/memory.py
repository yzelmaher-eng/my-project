"""
Memory API Routes
Handles personal information storage and retrieval
"""

from fastapi import APIRouter
from config import memory

router = APIRouter()

# ============================================
# MEMORY ENDPOINTS
# ============================================
@router.get("/api/memory")
async def get_memory():
    """Get all stored personal information"""
    return memory.get_memory_summary()

@router.delete("/api/memory")
async def clear_memory():
    """Clear all personal information"""
    result = memory.clear_personal_info()
    return {"message": result}