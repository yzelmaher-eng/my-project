"""
Agent Memory
Manages agent conversation memory
"""

from datetime import datetime
from typing import Dict, List, Optional
import structlog
from services.agents.registry import agent_registry
from services.agents.storage import agent_storage

logger = structlog.get_logger()


class AgentMemory:
    """
    Manages agent-specific memory storage.
    Handles adding, retrieving, and clearing conversation history.
    """
    
    DEFAULT_MEMORY_LIMIT = 50  # Keep last N messages
    
    def add_message(
        self,
        agent_id: str,
        role: str,
        content: str,
        metadata: Optional[Dict] = None
    ) -> bool:
        """
        Add a message to agent's memory.
        
        Args:
            agent_id: Agent to add memory to
            role: Message role (user/assistant/system)
            content: Message content
            metadata: Optional metadata dict
            
        Returns:
            True if added successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            logger.warning("agent_not_found", agent_id=agent_id)
            return False
        
        memory_entry = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        
        agent.memory.append(memory_entry)
        
        # Enforce memory limit
        if len(agent.memory) > self.DEFAULT_MEMORY_LIMIT:
            agent.memory = agent.memory[-self.DEFAULT_MEMORY_LIMIT:]
        
        agent.last_activity = datetime.now().isoformat()
        agent_storage.save_agents(agent_registry.agents)
        
        logger.debug(
            "memory_added",
            agent_id=agent_id,
            role=role,
            memory_size=len(agent.memory)
        )
        
        return True
    
    def get_messages(
        self,
        agent_id: str,
        last_n: Optional[int] = None
    ) -> List[Dict]:
        """
        Get agent's memory messages.
        
        Args:
            agent_id: Agent to retrieve memory from
            last_n: Number of recent messages (None = all)
            
        Returns:
            List of memory entries
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            logger.warning("agent_not_found", agent_id=agent_id)
            return []
        
        if last_n is None:
            return agent.memory.copy()
        
        return agent.memory[-last_n:] if agent.memory else []
    
    def get_conversation_context(
        self,
        agent_id: str,
        max_messages: int = 10
    ) -> List[Dict[str, str]]:
        """
        Get conversation context formatted for LLM.
        
        Args:
            agent_id: Agent to get context for
            max_messages: Maximum messages to include
            
        Returns:
            List of dicts with 'role' and 'content' keys
        """
        messages = self.get_messages(agent_id, max_messages)
        
        # Convert to LLM format (strip metadata)
        return [
            {"role": msg["role"], "content": msg["content"]}
            for msg in messages
        ]
    
    def clear_memory(self, agent_id: str) -> bool:
        """
        Clear all memory for an agent.
        
        Args:
            agent_id: Agent to clear memory for
            
        Returns:
            True if cleared successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            logger.warning("agent_not_found", agent_id=agent_id)
            return False
        
        memory_size = len(agent.memory)
        agent.memory = []
        agent_storage.save_agents(agent_registry.agents)
        
        logger.info(
            "memory_cleared",
            agent_id=agent_id,
            messages_cleared=memory_size
        )
        
        return True
    
    def get_memory_size(self, agent_id: str) -> int:
        """
        Get size of agent's memory.
        
        Args:
            agent_id: Agent to check
            
        Returns:
            Number of messages in memory
        """
        agent = agent_registry.get_agent(agent_id)
        return len(agent.memory) if agent else 0
    
    def search_memory(
        self,
        agent_id: str,
        query: str,
        max_results: int = 5
    ) -> List[Dict]:
        """
        Simple keyword search in agent memory.
        
        Args:
            agent_id: Agent to search
            query: Search query
            max_results: Maximum results to return
            
        Returns:
            List of matching memory entries
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            return []
        
        query_lower = query.lower()
        matches = [
            msg for msg in agent.memory
            if query_lower in msg["content"].lower()
        ]
        
        return matches[-max_results:] if matches else []


# Global memory manager
agent_memory = AgentMemory()