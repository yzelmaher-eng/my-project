"""
Memory Command Handlers
Handles special commands like remember#, show-memory#, etc.
"""

from typing import Optional
import asyncio
import structlog
from config import memory, rag

logger = structlog.get_logger()


async def handle_remember_command(info: str) -> tuple[bool, str]:
    """
    Handle remember# command to store personal information.
    
    Args:
        info: The information to remember
        
    Returns:
        Tuple of (is_memory_command, response_text)
    """
    if info:
        result = memory.add_personal_info(info)
        logger.info("memory_command_remember", info_length=len(info))
        return True, result
    else:
        return True, "❌ Please provide information to remember after 'remember#'"


async def handle_show_memory_command() -> tuple[bool, str]:
    """
    Handle show-memory# command to display stored information.
    
    Returns:
        Tuple of (is_memory_command, response_text)
    """
    summary = memory.get_memory_summary()
    
    if summary["total_entries"] == 0:
        response_text = "📋 No personal information stored yet, boss."
    else:
        response_text = f"📋 I have {summary['total_entries']} entries about you:\n\n"
        for entry in summary["entries"]:
            response_text += f"• {entry['info']}\n"
    
    logger.info("memory_command_show", entries=summary["total_entries"])
    return True, response_text


async def handle_history_stats_command(conversation_id: str) -> tuple[bool, str]:
    """
    Handle history-stats# command to show RAG statistics.
    
    Args:
        conversation_id: Current conversation ID
        
    Returns:
        Tuple of (is_memory_command, response_text)
    """
    stats = rag.get_all_stats()
    conv_stats = rag.get_conversation_summary(conversation_id)
    
    response_text = f"📊 RAG DATABASE STATS:\n\n"
    response_text += f"Total messages stored: {stats['total_messages']}\n"
    response_text += f"Embedding model: {stats['embedding_model']}\n"
    response_text += f"\nCurrent conversation:\n"
    response_text += f"  • Messages: {conv_stats.get('total_messages', 0)}\n"
    
    if conv_stats.get('first_message'):
        response_text += f"  • First: {conv_stats['first_message']}\n"
        response_text += f"  • Last: {conv_stats['last_message']}\n"
    
    logger.info("memory_command_stats", total_messages=stats['total_messages'])
    return True, response_text


async def handle_search_history_command(query: str) -> tuple[bool, str]:
    """
    Handle search-history# command to search past conversations.
    
    Args:
        query: Search query text
        
    Returns:
        Tuple of (is_memory_command, response_text)
    """
    if not query:
        return True, "❌ Please provide a search query after 'search-history#'"
    
    try:
        async with asyncio.timeout(5.0):
            results = await rag.search_similar(query=query, n_results=5)
    except asyncio.TimeoutError:
        logger.warning("rag_search_timeout", query=query[:50])
        results = []
    
    if results:
        response_text = f"🔍 Found {len(results)} relevant past conversations:\n\n"
        for i, r in enumerate(results, 1):
            role = r["metadata"]["role"]
            date = r["metadata"]["date"]
            content = r["content"][:100] + "..." if len(r["content"]) > 100 else r["content"]
            relevance = r["relevance_score"]
            response_text += f"{i}. [{date}] {role}: {content} (relevance: {relevance:.2f})\n\n"
    else:
        response_text = "🔍 No relevant conversations found."
    
    logger.info("memory_command_search", query_length=len(query), results=len(results))
    return True, response_text


async def process_memory_command(message: str, conversation_id: str) -> Optional[tuple[bool, str]]:
    """
    Check if message is a memory command and process it.
    
    Args:
        message: User message to check
        conversation_id: Current conversation ID
        
    Returns:
        Tuple of (is_memory_command, response_text) if it's a command, None otherwise
    """
    # Remember command
    if message.startswith("remember#"):
        info = message.replace("remember#", "").strip()
        return await handle_remember_command(info)
    
    # Show memory command
    if message.startswith("show-memory#"):
        return await handle_show_memory_command()
    
    # History stats command
    if message.startswith("history-stats#"):
        return await handle_history_stats_command(conversation_id)
    
    # Search history command
    if message.startswith("search-history#"):
        query = message.replace("search-history#", "").strip()
        return await handle_search_history_command(query)
    
    # Not a memory command
    return None