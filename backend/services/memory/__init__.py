"""
Memory Module - Clean exports for memory functionality

Usage:
    from services.memory import memory_manager
    
    # Add to conversation
    memory_manager.add_message(conv_id, "user", "Hello")
    
    # Get history
    history = memory_manager.get_conversation_history(conv_id)
    
    # Store personal info
    memory_manager.add_personal_info("User loves Python")
"""

from .manager import MemoryManager, memory_manager
from .short_term import ShortTermMemory
from .long_term import LongTermMemory

__all__ = [
    "MemoryManager",
    "memory_manager",
    "ShortTermMemory",
    "LongTermMemory"
]