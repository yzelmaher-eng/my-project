"""
RAG Engine - Retrieval Augmented Generation System
Uses ChromaDB + Ollama embeddings for semantic search of past conversations
"""

import chromadb
from chromadb.config import Settings
import asyncio
from utils.async_ollama import ollama_client
import structlog
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import json

logger = structlog.get_logger()

class RAGEngine:
    def __init__(self, 
                 persist_directory: str = "data/chroma_db",
                 embedding_model: str = "nomic-embed-text:latest",
                 collection_name: str = "conversations"):

        self.embedding_model = embedding_model
        self.persist_directory = persist_directory
        
        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(anonymized_telemetry=False)
        )
        
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"description": "JARVIS conversation history with embeddings"}
        )
        
        logger.info("rag_initialized", stored_conversations=self.collection.count())
    
    async def _get_embedding(self, text: str) -> List[float]:
        """Generate embeddings asynchronously"""
        try:
            response = await ollama_client.embeddings(
                model=self.embedding_model,
                prompt=text
            )
            return response["embedding"]
        except Exception as e:
            logger.error("embedding_error", error=str(e), text_length=len(text))
            return [0.0] * 768  # Return zero vector on error
    
    async def save_message(self, 
                     role: str, 
                     content: str, 
                     conversation_id: str = "default",
                     metadata: Optional[Dict] = None):
        """Save message asynchronously"""
        now = datetime.now()
        timestamp_iso = now.isoformat()
        timestamp_unix = now.timestamp()

        doc_id = f"{conversation_id}_{role}_{timestamp_iso}"
        
        msg_metadata = {
            "role": role,
            "conversation_id": conversation_id,
            "timestamp": timestamp_iso,
            "timestamp_unix": timestamp_unix,
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S")
        }
        
        if metadata:
            msg_metadata.update(metadata)
        
        # ASYNC embedding generation
        embedding = await self._get_embedding(content)
        
        try:
            self.collection.add(
                ids=[doc_id],
                embeddings=[embedding],
                documents=[content],
                metadatas=[msg_metadata]
            )
            logger.debug("rag_message_saved", doc_id=doc_id, role=role)
        except Exception as e:
            logger.error("rag_save_error", error=str(e), doc_id=doc_id)
    
    async def search_similar(self, 
                       query: str, 
                       n_results: int = 5,
                       conversation_id: Optional[str] = None,
                       days_back: Optional[int] = None) -> List[Dict]:
        """Search similar messages asynchronously"""
        
        # ASYNC embedding generation
        query_embedding = await self._get_embedding(query)
        where_filter = {}
        
        if conversation_id:
            where_filter["conversation_id"] = conversation_id
        
        if days_back:
            cutoff_ts = (datetime.now() - timedelta(days=days_back)).timestamp()
            where_filter["timestamp_unix"] = {"$gte": cutoff_ts}
        
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=where_filter if where_filter else None
            )
            
            formatted_results = []
            if results["documents"] and results["documents"][0]:
                for i in range(len(results["documents"][0])):
                    formatted_results.append({
                        "content": results["documents"][0][i],
                        "metadata": results["metadatas"][0][i],
                        "distance": results["distances"][0][i],
                        "relevance_score": 1 - results["distances"][0][i]
                    })
            
            logger.debug("rag_search_completed", results=len(formatted_results), query_length=len(query))
            return formatted_results
            
        except Exception as e:
            logger.error("rag_search_error", error=str(e))
            return []
    
    async def get_smart_context(self, 
                          current_query: str,
                          conversation_id: str = "default",
                          max_results: int = 3,
                          relevance_threshold: float = 0.7) -> str:
        """Get smart context asynchronously with parallel queries"""
        
        # Run two searches in parallel
        recent_task = self.search_similar(
            query=current_query,
            n_results=max_results * 2,
            days_back=7
        )
        
        all_time_task = self.search_similar(
            query=current_query,
            n_results=max_results * 2
        )
        
        # Wait for both to complete
        recent_results, all_time_results = await asyncio.gather(
            recent_task,
            all_time_task,
            return_exceptions=True
        )
        
        # Combine results
        if isinstance(recent_results, Exception):
            logger.error("rag_recent_search_failed", error=str(recent_results))
            recent_results = []
        
        if isinstance(all_time_results, Exception):
            logger.error("rag_alltime_search_failed", error=str(all_time_results))
            all_time_results = []
        
        combined = recent_results + all_time_results
        
        # Filter by relevance
        relevant_results = [
            r for r in combined 
            if r.get("relevance_score", 0) >= relevance_threshold
        ][:max_results]
        
        if not relevant_results:
            return ""
        
        context = "\n\n🕒 RELEVANT PAST CONVERSATIONS:\n"
        for i, result in enumerate(relevant_results, 1):
            role = result["metadata"]["role"]
            content = result["content"]
            date = result["metadata"]["date"]
            relevance = result["relevance_score"]
            emoji = "👤" if role == "user" else "🤖"
            context += f"{i}. [{date}] {emoji} {role.upper()}: {content} (relevance: {relevance:.2f})\n"
        
        return context
    
    def get_conversation_summary(self, conversation_id: str = "default") -> Dict:
        """Get conversation summary (synchronous - no embedding needed)"""
        try:
            results = self.collection.get(
                where={"conversation_id": conversation_id}
            )
            
            if not results["documents"]:
                return {
                    "total_messages": 0,
                    "conversation_id": conversation_id
                }
            
            dates = [m["date"] for m in results["metadatas"]]
            
            return {
                "total_messages": len(results["documents"]),
                "conversation_id": conversation_id,
                "first_message": min(dates),
                "last_message": max(dates),
                "user_messages": sum(1 for m in results["metadatas"] if m["role"] == "user"),
                "assistant_messages": sum(1 for m in results["metadatas"] if m["role"] == "assistant")
            }
            
        except Exception as e:
            logger.error("rag_summary_error", error=str(e))
            return {
                "total_messages": 0,
                "conversation_id": conversation_id,
                "error": str(e)
            }
    
    def get_all_stats(self) -> Dict:
        """Get all RAG stats (synchronous - no embedding needed)"""
        return {
            "total_messages": self.collection.count(),
            "embedding_model": self.embedding_model,
            "collection_name": self.collection.name
        }
    
    def clear_conversation(self, conversation_id: str):
        """Clear specific conversation (synchronous - no embedding needed)"""
        try:
            results = self.collection.get(
                where={"conversation_id": conversation_id}
            )
            
            if results["ids"]:
                self.collection.delete(ids=results["ids"])
                logger.info("rag_conversation_cleared", conversation_id=conversation_id, messages_deleted=len(results['ids']))
                return len(results["ids"])
            return 0
            
        except Exception as e:
            logger.error("rag_clear_error", error=str(e))
            return 0
    
    def clear_all(self):
        """Clear all conversations (synchronous - no embedding needed)"""
        try:
            count = self.collection.count()
            all_data = self.collection.get()
            if all_data["ids"]:
                self.collection.delete(ids=all_data["ids"])
            logger.info("rag_all_cleared", messages_deleted=count)
            return count
        except Exception as e:
            logger.error("rag_clear_all_error", error=str(e))
            return 0