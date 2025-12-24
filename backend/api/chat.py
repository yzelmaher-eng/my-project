"""
Chat API Routes - THIN ROUTING LAYER
Handles HTTP requests, delegates everything to services
"""

from fastapi import APIRouter, HTTPException
import structlog
import time

from .chat_handlers import process_memory_command
from .chat_models import ChatRequest, ChatResponse
from services.chat.orchestrator import ChatOrchestrator

logger = structlog.get_logger()
router = APIRouter()

# Initialize orchestrator (singleton pattern)
orchestrator = ChatOrchestrator()


# ============================================
# MAIN CHAT ENDPOINT
# ============================================
@router.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint - pure routing, zero business logic
    
    Responsibilities:
    - Parse HTTP request
    - Check for memory commands
    - Delegate to orchestrator
    - Return HTTP response
    
    Does NOT:
    - Process messages (that's orchestrator)
    - Call LLMs (that's llm_caller)
    - Execute code (that's tool_executor)
    """
    start_time = time.time()
    
    try:
        # Quick check for memory commands (special case)
        memory_result = await process_memory_command(
            request.message.strip(),
            request.conversation_id
        )
        
        if memory_result:
            is_memory_cmd, response_text = memory_result
            return ChatResponse(
                response=response_text,
                model=request.model,
                is_memory_command=True,
                response_time_ms=(time.time() - start_time) * 1000
            )
        
        # Delegate everything to orchestrator
        response = await orchestrator.process_chat(request, start_time)
        return response
    
    except HTTPException:
        # Re-raise HTTP exceptions (they already have proper status codes)
        raise
    
    except Exception as e:
        logger.error("chat_endpoint_error", error=str(e), exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(e)}"
        )


# ============================================
# TOOL TEST ENDPOINT
# ============================================
@router.get('/api/test-tool')
async def test_tool():
    """
    Test tool execution system
    
    Returns:
        Tool system status and test results
    """
    try:
        return await orchestrator.test_tools()
    
    except Exception as e:
        logger.error("tool_test_error", error=str(e))
        return {
            "success": False,
            "error": str(e)
        }