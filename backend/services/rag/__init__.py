"""
RAG Module - Retrieval Augmented Generation

All RAG-related functionality:
- Vector database management
- Embedding generation
- Semantic search
- Context retrieval
"""

try:
    from .engine import RAGEngine
except ImportError:
    pass

__all__ = [
    "RAGEngine",
]