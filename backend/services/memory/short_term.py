"""
Short-Term Memory - In-memory conversation history
Handles recent messages for context window
"""

from typing import List, Dict


class ShortTermMemory:
    """Manages recent conversation history (in-memory only)"""
    
    def __init__(self, max_messages: int = 20):
        """
        Initialize short-term memory
        
        Args:
            max_messages: Maximum number of messages to keep per conversation
        """
        self.max_messages = max_messages
        self.conversations: Dict[str, List[Dict]] = {}
    
    def add_message(self, conversation_id: str, role: str, content: str) -> None:
        """
        Add a message to conversation history
        
        Args:
            conversation_id: Unique conversation identifier
            role: "user" or "assistant"
            content: Message content
        """
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = []
        
        self.conversations[conversation_id].append({
            "role": role,
            "content": content
        })
        
        # Keep only last N messages (sliding window)
        if len(self.conversations[conversation_id]) > self.max_messages:
            self.conversations[conversation_id] = \
                self.conversations[conversation_id][-self.max_messages:]
    
    def get_history(self, conversation_id: str) -> List[Dict]:
        """
        Get conversation history for LLM context
        
        Args:
            conversation_id: Conversation to retrieve
            
        Returns:
            List of messages in format: [{"role": "user", "content": "..."}]
        """
        return self.conversations.get(conversation_id, [])
    
    def get_context_summary(self, conversation_id: str) -> str:
        """
        Get a human-readable summary of the conversation
        
        Args:
            conversation_id: Conversation to summarize
            
        Returns:
            Formatted string summary
        """
        history = self.get_history(conversation_id)
        if not history:
            return "No conversation history"
        
        summary = f"Last {len(history)} messages:\n"
        for msg in history[-5:]:  # Last 5 for brevity
            role_emoji = "👤" if msg["role"] == "user" else "🤖"
            preview = msg["content"][:50] + "..." if len(msg["content"]) > 50 else msg["content"]
            summary += f"{role_emoji} {msg['role']}: {preview}\n"
        
        return summary
    
    def clear(self, conversation_id: str) -> None:
        """
        Clear specific conversation from memory
        
        Args:
            conversation_id: Conversation to clear
        """
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
    
    def clear_all(self) -> None:
        """Clear all conversations from memory"""
        self.conversations.clear()
    
    def get_stats(self) -> Dict:
        """
        Get memory statistics
        
        Returns:
            Dictionary with stats about stored conversations
        """
        return {
            "total_conversations": len(self.conversations),
            "total_messages": sum(len(msgs) for msgs in self.conversations.values()),
            "conversations": {
                conv_id: len(msgs) 
                for conv_id, msgs in self.conversations.items()
            }
        }