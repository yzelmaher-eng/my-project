"""
Context Building & System Prompts
Handles RAG context, system prompts, and conversation history
"""

import asyncio
import structlog
from typing import Optional
from config import config, memory, rag, conversations

logger = structlog.get_logger()


def get_base_system_prompt(prompt_style: str = "default") -> str:
    """
    Get base system prompt for given style.
    
    Args:
        prompt_style: Style name (default, coding, etc.)
        
    Returns:
        System prompt text
    """
    if prompt_style not in config["system_prompts"]:
        prompt_style = "default"
    
    return config["system_prompts"][prompt_style]["prompt"]


def get_llm_tool_instructions() -> str:
    """
    Get instructions for LLM function calling (search, etc.)
    
    Returns:
        LLM tool calling instructions
    """
    return """

🛠️ AVAILABLE TOOLS:

You have access to real-time tools. Use them when you need CURRENT information!

**search_web**: Search the web for current information
- When to use: For news, weather, prices, current events, recent developments, etc.
- Parameters:
  - query (string): Your search query
  - num_results (integer, optional): Number of results (default: 5)

**When you need current information, you MUST use tools!**

Examples of when to search:
- "What's the latest AI news?" → YES, search needed
- "Weather in Paris?" → YES, search needed  
- "Who won yesterday's game?" → YES, search needed
- "What is Python?" → NO, you know this
- "Explain quantum physics" → NO, you know this

TO USE A TOOL:
Respond with ONLY a JSON object in this format:

```json
{
  "tool": "search_web",
  "arguments": {
    "query": "latest AI developments 2024",
    "num_results": 5
  }
}
```

IMPORTANT:
- When you use a tool, respond with ONLY the JSON
- The search results will be provided to you
- Then you can answer using the search results
- Don't apologize for not having real-time access - you DO have it via tools!
"""


def get_tool_execution_prompt() -> str:
    """
    Get prompt instructions for code execution mode.
    
    Returns:
        Tool execution instructions
    """
    return """

🔧 CRITICAL INSTRUCTIONS - CODE EXECUTION MODE:

You MUST write actual executable Python code in code blocks when asked to solve problems.

WRONG way (don't do this):
"Here's code to calculate 2+2: result = 2+2"

RIGHT way (always do this):
```python
result = 2 + 2
print(f"The result is: {result}")
```

RULES:
1. ALWAYS use ```python code blocks
2. ALWAYS include print() statements to show results
3. Code will be AUTOMATICALLY EXECUTED - you'll see the output
4. After execution, the output will be shown to the user

Example conversation:
User: "Calculate 2+2"
You: "I'll calculate that for you:

```python
result = 2 + 2
print(f"2 + 2 = {result}")
```"

[System executes code and shows: "2 + 2 = 4"]

ALWAYS write executable code in ```python blocks. Don't just describe - EXECUTE!
"""


def get_personal_context() -> str:
    """
    Get personal information context from memory.
    
    Returns:
        Personal context text or empty string
    """
    return memory.get_personal_info_context()


async def get_rag_context(
    query: str, 
    conversation_id: str, 
    use_rag: bool = True
) -> tuple[str, int]:
    """
    Get RAG context for the query.
    
    Args:
        query: Current user query
        conversation_id: Current conversation ID
        use_rag: Whether to use RAG
        
    Returns:
        Tuple of (rag_context_text, source_count)
    """
    if not use_rag:
        return "", 0
    
    try:
        async with asyncio.timeout(3.0):
            rag_context = await rag.get_smart_context(
                current_query=query,
                conversation_id=conversation_id,
                max_results=config["rag"]["top_k"],
                relevance_threshold=0.7
            )
            
            if rag_context:
                source_count = rag_context.count("\n") - 1
                logger.info("rag_context_retrieved", sources=source_count)
                return rag_context, source_count
            
            return "", 0
            
    except asyncio.TimeoutError:
        logger.warning("rag_context_timeout")
        return "", 0
    except Exception as e:
        logger.error("rag_context_error", error=str(e))
        return "", 0


def build_system_prompt(
    prompt_style: str = "default",
    enable_tools: bool = False,
    has_file: bool = False,
    file_info: Optional[dict] = None
) -> str:
    """
    Build complete system prompt with all contexts.
    
    Args:
        prompt_style: Prompt style to use
        enable_tools: Whether tools (search + code) are enabled
        has_file: Whether a file is uploaded
        file_info: File metadata if uploaded
        
    Returns:
        Complete system prompt
    """
    # Start with base prompt
    system_prompt = get_base_system_prompt(prompt_style)
    
    # Add file handling instructions
    if has_file and file_info:
        from api.chat_file_processor import get_file_context_prompt
        system_prompt += get_file_context_prompt(file_info)
    
    # Add tool instructions (both LLM tools and code execution)
    if enable_tools:
        # LLM function calling (search, etc.)
        system_prompt += get_llm_tool_instructions()
        
        # Code execution
        system_prompt += get_tool_execution_prompt()
    
    # Add personal context
    personal_context = get_personal_context()
    if personal_context:
        system_prompt += personal_context
    
    return system_prompt


async def build_full_context(
    user_message: str,
    conversation_id: str,
    prompt_style: str = "default",
    enable_tools: bool = False,
    use_rag: bool = True,
    has_file: bool = False,
    file_info: Optional[dict] = None
) -> tuple[str, str, int]:
    """
    Build complete context including system prompt, RAG, and history.
    
    Args:
        user_message: User's message
        conversation_id: Current conversation ID
        prompt_style: Prompt style to use
        enable_tools: Whether tools are enabled
        use_rag: Whether to use RAG
        has_file: Whether file is uploaded
        file_info: File metadata
        
    Returns:
        Tuple of (system_prompt, rag_context, rag_sources_count)
    """
    # Build system prompt
    system_prompt = build_system_prompt(
        prompt_style=prompt_style,
        enable_tools=enable_tools,
        has_file=has_file,
        file_info=file_info
    )
    
    # Get RAG context
    rag_context, rag_sources = await get_rag_context(
        query=user_message,
        conversation_id=conversation_id,
        use_rag=use_rag
    )
    
    # Add RAG context to system prompt
    if rag_context:
        system_prompt += rag_context
    
    return system_prompt, rag_context, rag_sources


def get_conversation_history(conversation_id: str) -> list:
    """
    Get conversation history for given ID.
    
    Args:
        conversation_id: Conversation ID
        
    Returns:
        List of message dictionaries
    """
    return conversations.get_conversation_history(conversation_id)