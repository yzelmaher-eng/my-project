"""
RAG (Retrieval Augmented Generation) API Routes
Handles conversation history search and management via ChromaDB
"""

from fastapi import APIRouter
from config import rag

router = APIRouter()

# ============================================
# RAG ENDPOINTS
# ============================================
@router.get("/api/rag/stats")
async def get_rag_stats():
    """Get RAG database statistics"""
    overall_stats = rag.get_all_stats()
    default_conv_stats = rag.get_conversation_summary("default")
    
    return {
        "overall": overall_stats,
        "current_conversation": default_conv_stats
    }

@router.post("/api/rag/search")
async def search_rag(query: str, n_results: int = 5):
    """Search past conversations semantically"""
    results = rag.search_similar(query=query, n_results=n_results)
    return {"query": query, "results": results}

@router.delete("/api/rag/conversation/{conversation_id}")
async def clear_rag_conversation(conversation_id: str):
    """Clear specific conversation from RAG"""
    deleted_count = rag.clear_conversation(conversation_id)
    return {"conversation_id": conversation_id, "deleted_messages": deleted_count}

@router.delete("/api/rag/all")
async def clear_all_rag():
    """⚠️ Clear ALL RAG history - use with caution"""
    deleted_count = rag.clear_all()
    return {"message": "All RAG history cleared", "deleted_messages": deleted_count}