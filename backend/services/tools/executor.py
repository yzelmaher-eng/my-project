"""
Tool Executor Service - Clean abstraction for code execution
Handles extraction and execution of code blocks from AI responses
"""

import structlog
from typing import Tuple, List, Dict, Any, Optional

# Try importing agent tools
try:
    from services.agents.tools import agent_tools
    TOOLS_AVAILABLE = True
except ImportError as e:
    structlog.get_logger().warning("agent_tools_unavailable", error=str(e))
    TOOLS_AVAILABLE = False

logger = structlog.get_logger()


class ToolExecutor:
    """
    Clean tool execution abstraction
    
    Responsibilities:
    - Detect code blocks in AI responses
    - Extract and validate code
    - Execute code safely
    - Format execution results
    """
    
    def __init__(self, default_timeout: int = 300):
        """
        Initialize tool executor
        
        Args:
            default_timeout: Default execution timeout in seconds
        """
        self.default_timeout = default_timeout
    
    async def execute_if_present(
        self,
        ai_response: str,
        timeout: Optional[int] = None
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Check AI response for code blocks and execute them
        
        Args:
            ai_response: AI's text response
            timeout: Optional custom timeout
        
        Returns:
            Tuple of (updated_response, tool_calls_history)
        """
        tool_calls_history = []
        
        # Check if tools are available
        if not TOOLS_AVAILABLE:
            logger.debug("tools_not_available_skipping_execution")
            return ai_response, tool_calls_history
        
        # Detect code blocks
        has_code = self._detect_code_blocks(ai_response)
        
        if not has_code:
            return ai_response, tool_calls_history
        
        logger.info("code_detected_in_response", response_preview=ai_response[:100])
        
        # Extract and execute
        updated_response, tool_call = await self._extract_and_execute(
            ai_response,
            timeout or self.default_timeout
        )
        
        if tool_call:
            tool_calls_history.append(tool_call)
        
        return updated_response, tool_calls_history
    
    def _detect_code_blocks(self, text: str) -> bool:
        """
        Detect if text contains executable code blocks
        
        Args:
            text: Text to analyze
        
        Returns:
            True if code blocks detected
        """
        text_lower = text.lower()
        has_python = "```python" in text_lower
        has_generic = "```" in text and not has_python
        
        return has_python or has_generic
    
    async def _extract_and_execute(
        self,
        ai_response: str,
        timeout: int
    ) -> Tuple[str, Optional[Dict[str, Any]]]:
        """
        Extract code from response and execute it
        
        Args:
            ai_response: AI's response text
            timeout: Execution timeout
        
        Returns:
            Tuple of (updated_response, tool_call_record)
        """
        try:
            # Extract code blocks
            code_result = agent_tools.extract_code_from_text(ai_response)
            
            if not (code_result["success"] and code_result["code_blocks"]):
                logger.warning("code_extraction_failed", result=code_result)
                return ai_response, None
            
            # Get first code block (for now, execute only first block)
            code = code_result["code_blocks"][0]
            
            logger.info(
                "executing_code",
                code_length=len(code),
                timeout=timeout,
                preview=code[:100]
            )
            
            # Execute code
            exec_result = agent_tools.execute_python_code(
                code=code,
                timeout=timeout
            )
            
            # Build tool call record
            tool_call = {
                "tool": "execute_python_code",
                "arguments": {"code": code, "timeout": timeout},
                "result": exec_result
            }
            
            # Append execution result to response
            updated_response = self._format_response_with_result(
                ai_response,
                exec_result
            )
            
            logger.info(
                "code_execution_completed",
                success=exec_result["success"],
                output_length=len(exec_result.get("output", ""))
            )
            
            return updated_response, tool_call
            
        except Exception as e:
            logger.error("code_execution_error", error=str(e), exc_info=True)
            return ai_response, None
    
    def _format_response_with_result(
        self,
        original_response: str,
        exec_result: Dict[str, Any]
    ) -> str:
        """
        Append execution result to AI response
        
        Args:
            original_response: Original AI response
            exec_result: Execution result dictionary
        
        Returns:
            Updated response with execution results
        """
        if exec_result["success"]:
            output = exec_result.get("output", "")
            return (
                f"{original_response}\n\n"
                f"✅ **Execution Result:**\n```\n{output}\n```"
            )
        else:
            error = exec_result.get("error", "Unknown error")
            return (
                f"{original_response}\n\n"
                f"❌ **Execution Error:**\n```\n{error}\n```"
            )
    
    async def test_execution(self) -> Dict[str, Any]:
        """
        Test tool execution system
        
        Returns:
            Test result dictionary
        """
        if not TOOLS_AVAILABLE:
            return {
                "success": False,
                "error": "Agent tools not available",
                "available": False
            }
        
        try:
            test_code = "print('Hello from tool executor!')\nprint(2 + 2)"
            
            result = agent_tools.execute_python_code(
                code=test_code,
                timeout=10
            )
            
            return {
                "success": True,
                "message": "Tool executor working correctly!",
                "test_result": result,
                "available": True
            }
            
        except Exception as e:
            logger.error("tool_test_failed", error=str(e))
            return {
                "success": False,
                "error": str(e),
                "available": True  # Available but errored
            }
    
    def is_available(self) -> bool:
        """Check if tool execution is available"""
        return TOOLS_AVAILABLE