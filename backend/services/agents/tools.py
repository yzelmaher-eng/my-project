"""
Agent Tools - Provides tools that agents can use autonomously
Includes code execution, file operations, and more
"""

import structlog
from typing import Dict, Any, List, Optional
from services.code.docker import docker_executor
import json
import re

logger = structlog.get_logger()

class AgentTools:
    """Collection of tools that agents can use"""
    
    def __init__(self):
        self.tools = {
            "execute_python_code": self.execute_python_code,
            "execute_python_with_retry": self.execute_python_with_retry,
            "validate_python_syntax": self.validate_python_syntax,
            "extract_code_from_text": self.extract_code_from_text,
        }
    
    def get_available_tools(self) -> List[str]:
        """Get list of available tool names"""
        return list(self.tools.keys())
    
    def get_tool_descriptions(self) -> Dict[str, str]:
        """Get descriptions of all available tools"""
        return {
            "execute_python_code": "Execute Python code in isolated Docker container. Returns output or error.",
            "execute_python_with_retry": "Execute Python code with automatic retry on failure (up to 3 attempts).",
            "validate_python_syntax": "Check if Python code has valid syntax without executing it.",
            "extract_code_from_text": "Extract Python code blocks from text/markdown."
        }
    
    def call_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """Call a tool by name with arguments"""
        if tool_name not in self.tools:
            return {
                "success": False,
                "error": f"Tool '{tool_name}' not found. Available: {self.get_available_tools()}"
            }
        
        try:
            return self.tools[tool_name](**kwargs)
        except Exception as e:
            logger.error("tool_execution_failed", tool=tool_name, error=str(e))
            return {
                "success": False,
                "error": f"Tool execution failed: {str(e)}"
            }
    
    # ==================== CODE EXECUTION TOOLS ====================
    
    def execute_python_code(
        self,
        code: str,
        timeout: int = 300,
        requirements: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Execute Python code in Docker container
        
        Args:
            code: Python code to execute
            timeout: Max execution time in seconds
            requirements: List of pip packages needed
        
        Returns:
            Dict with success, output, error, execution_time
        """
        logger.info("agent_executing_code", code_length=len(code))
        
        if not docker_executor.is_available():
            return {
                "success": False,
                "error": "Docker is not available. Please start Docker Desktop.",
                "output": "",
                "tool": "execute_python_code"
            }
        
        # Execute the code
        result = docker_executor.execute_python(
            code=code,
            timeout=timeout,
            requirements=requirements
        )
        
        # Add tool metadata
        result["tool"] = "execute_python_code"
        
        logger.info(
            "agent_code_executed",
            success=result["success"],
            execution_time=result.get("execution_time", 0)
        )
        
        return result
    
    def execute_python_with_retry(
        self,
        code: str,
        max_retries: int = 3,
        timeout: int = 300,
        requirements: Optional[List[str]] = None,
        error_callback: Optional[callable] = None
    ) -> Dict[str, Any]:
        """
        Execute Python code with automatic retry on failure
        
        Args:
            code: Python code to execute
            max_retries: Maximum number of retry attempts
            timeout: Max execution time per attempt
            requirements: List of pip packages
            error_callback: Optional function to call with error for fixing
        
        Returns:
            Dict with success, output, error, attempts, execution_time
        """
        attempts = []
        
        for attempt in range(1, max_retries + 1):
            logger.info("code_execution_attempt", attempt=attempt, max_retries=max_retries)
            
            result = self.execute_python_code(
                code=code,
                timeout=timeout,
                requirements=requirements
            )
            
            attempts.append({
                "attempt": attempt,
                "success": result["success"],
                "output": result.get("output", ""),
                "error": result.get("error", ""),
                "execution_time": result.get("execution_time", 0)
            })
            
            if result["success"]:
                logger.info("code_execution_succeeded", attempt=attempt)
                return {
                    "success": True,
                    "output": result["output"],
                    "attempts": attempts,
                    "total_attempts": attempt,
                    "tool": "execute_python_with_retry"
                }
            
            # If we have more retries and a callback, try to fix the code
            if attempt < max_retries and error_callback:
                logger.info("attempting_code_fix", attempt=attempt)
                try:
                    code = error_callback(code, result.get("error", ""))
                except Exception as e:
                    logger.error("error_callback_failed", error=str(e))
                    break
        
        # All retries failed
        logger.error("code_execution_failed_all_attempts", total_attempts=len(attempts))
        return {
            "success": False,
            "error": "Code execution failed after all retry attempts",
            "attempts": attempts,
            "total_attempts": len(attempts),
            "tool": "execute_python_with_retry"
        }
    
    def validate_python_syntax(self, code: str) -> Dict[str, Any]:
        """
        Validate Python code syntax without executing
        
        Args:
            code: Python code to validate
        
        Returns:
            Dict with valid (bool) and error (if any)
        """
        import ast
        
        try:
            ast.parse(code)
            return {
                "valid": True,
                "message": "Syntax is valid",
                "tool": "validate_python_syntax"
            }
        except SyntaxError as e:
            return {
                "valid": False,
                "error": str(e),
                "line": e.lineno,
                "offset": e.offset,
                "tool": "validate_python_syntax"
            }
    
    def extract_code_from_text(self, text: str) -> Dict[str, Any]:
        """
        Extract Python code blocks from text/markdown
        
        Args:
            text: Text containing code blocks
        
        Returns:
            Dict with code blocks found
        """
        # Match ```python ... ``` or ``` ... ```
        pattern = r'```(?:python)?\n(.*?)```'
        matches = re.findall(pattern, text, re.DOTALL)
        
        if not matches:
            # Try to find any code-like content (indented blocks)
            lines = text.split('\n')
            code_lines = [line for line in lines if line.startswith('    ') or line.startswith('\t')]
            if code_lines:
                matches = ['\n'.join(line.strip() for line in code_lines)]
        
        return {
            "success": len(matches) > 0,
            "code_blocks": matches,
            "count": len(matches),
            "tool": "extract_code_from_text"
        }


# ==================== TOOL INTEGRATION FOR OLLAMA ====================

def get_ollama_tool_definitions() -> List[Dict]:
    """
    Get tool definitions in Ollama function calling format
    
    These can be passed to Ollama models that support function calling
    """
    return [
        {
            "type": "function",
            "function": {
                "name": "execute_python_code",
                "description": "Execute Python code in an isolated Docker container. Use this when you need to run Python code, test algorithms, process data, or validate solutions.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "code": {
                            "type": "string",
                            "description": "The Python code to execute"
                        },
                        "requirements": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "List of pip packages required (optional). Example: ['numpy', 'pandas']"
                        },
                        "timeout": {
                            "type": "integer",
                            "description": "Maximum execution time in seconds (default: 300)"
                        }
                    },
                    "required": ["code"]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "validate_python_syntax",
                "description": "Check if Python code has valid syntax without executing it. Use this before executing code to catch syntax errors.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "code": {
                            "type": "string",
                            "description": "The Python code to validate"
                        }
                    },
                    "required": ["code"]
                }
            }
        }
    ]


def process_tool_call(tool_name: str, tool_arguments: Dict) -> Dict[str, Any]:
    """
    Process a tool call from the LLM
    
    Args:
        tool_name: Name of the tool to call
        tool_arguments: Arguments to pass to the tool
    
    Returns:
        Tool execution result
    """
    agent_tools = AgentTools()
    return agent_tools.call_tool(tool_name, **tool_arguments)


# Singleton instance
agent_tools = AgentTools()