"""
RAG Saver - Handles background saving of messages to RAG
"""

import structlog
from config import rag

logger = structlog.get_logger()


class RAGSaver:
    """Handles saving messages to RAG in background"""
    
    async def save(
        self, 
        user_message: str, 
        ai_response: str, 
        conversation_id: str
    ):
        """Save both user and assistant messages to RAG"""
        try:
            await rag.save_message(
                role="user", 
                content=user_message, 
                conversation_id=conversation_id
            )
            await rag.save_message(
                role="assistant", 
                content=ai_response, 
                conversation_id=conversation_id
            )
            logger.debug("rag_save_completed", conversation_id=conversation_id)
        except Exception as e:
            logger.error("rag_save_failed", error=str(e), conversation_id=conversation_id)