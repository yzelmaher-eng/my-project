"""
Memory Manager - Unified interface for all memory types
Provides simple API for accessing short-term and long-term memory
"""

from typing import List, Dict
from .short_term import ShortTermMemory
from .long_term import LongTermMemory


class MemoryManager:
    """
    Unified memory interface - combines short-term and long-term memory
    
    Use this as the main entry point for all memory operations
    """
    
    def __init__(
        self, 
        max_conversation_messages: int = 20,
        personal_info_path: str = "data/personal_info.json"
    ):
        """
        Initialize memory manager with both memory types
        
        Args:
            max_conversation_messages: Max messages in conversation history
            personal_info_path: Path to persistent storage file
        """
        self.short_term = ShortTermMemory(max_messages=max_conversation_messages)
        self.long_term = LongTermMemory(filepath=personal_info_path)
    
    # ==========================================
    # SHORT-TERM MEMORY (Conversation History)
    # ==========================================
    
    def add_message(self, conversation_id: str, role: str, content: str) -> None:
        """Add message to conversation history"""
        self.short_term.add_message(conversation_id, role, content)
    
    def get_conversation_history(self, conversation_id: str) -> List[Dict]:
        """Get recent conversation messages for LLM context"""
        return self.short_term.get_history(conversation_id)
    
    def clear_conversation(self, conversation_id: str) -> None:
        """Clear specific conversation from memory"""
        self.short_term.clear(conversation_id)
    
    # ==========================================
    # LONG-TERM MEMORY (Personal Information)
    # ==========================================
    
    def add_personal_info(self, info: str) -> str:
        """Store persistent personal information"""
        return self.long_term.add(info)
    
    def get_personal_info(self) -> List[Dict]:
        """Get all stored personal information"""
        return self.long_term.get_all()
    
    def search_personal_info(self, query: str) -> List[Dict]:
        """Search personal info by keyword"""
        return self.long_term.search(query)
    
    def clear_personal_info(self) -> str:
        """Clear all persistent personal information"""
        return self.long_term.clear()
    
    # ==========================================
    # COMBINED CONTEXT FOR LLM
    # ==========================================
    
    def build_full_context(self, conversation_id: str) -> Dict:
        """
        Build complete memory context for LLM
        
        Returns:
            Dictionary with both conversation history and personal info
        """
        return {
            "conversation_history": self.short_term.get_history(conversation_id),
            "personal_info_context": self.long_term.get_context_for_llm(),
            "personal_info_entries": self.long_term.get_all()
        }
    
    def get_system_prompt_context(self, conversation_id: str) -> str:
        """
        Get memory context formatted for system prompt injection
        
        Args:
            conversation_id: Current conversation ID
            
        Returns:
            Formatted string to inject into system prompt
        """
        # Get personal info context
        personal_context = self.long_term.get_context_for_llm()
        
        # Get conversation summary
        conv_summary = self.short_term.get_context_summary(conversation_id)
        
        if personal_context:
            return personal_context
        
        return ""
    
    # ==========================================
    # STATISTICS & MONITORING
    # ==========================================
    
    def get_memory_stats(self) -> Dict:
        """
        Get comprehensive memory statistics
        
        Returns:
            Dictionary with stats from all memory types
        """
        return {
            "short_term": self.short_term.get_stats(),
            "long_term": self.long_term.get_summary()
        }
    
    def clear_all_memory(self) -> Dict[str, str]:
        """
        Clear ALL memory (use with caution!)
        
        Returns:
            Status messages for each memory type
        """
        self.short_term.clear_all()
        long_term_msg = self.long_term.clear()
        
        return {
            "short_term": "All conversations cleared",
            "long_term": long_term_msg
        }


# ==========================================
# GLOBAL INSTANCE (Singleton Pattern)
# ==========================================

# Create single instance for use across application
memory_manager = MemoryManager()

# Convenience exports for backward compatibility
def add_message(conversation_id: str, role: str, content: str):
    """Legacy function - use memory_manager.add_message() instead"""
    memory_manager.add_message(conversation_id, role, content)

def get_conversation_history(conversation_id: str) -> List[Dict]:
    """Legacy function - use memory_manager.get_conversation_history() instead"""
    return memory_manager.get_conversation_history(conversation_id)