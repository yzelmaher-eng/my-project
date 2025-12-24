"""
LLM Caller Service - Clean abstraction for LLM interactions
Handles both reasoning-enabled and standard Ollama calls
NOW WITH TOOL SUPPORT (Function Calling)
"""

import structlog
import asyncio
import json
from typing import Optional, Tuple, List, Dict, Any
from fastapi import HTTPException

from utils.async_ollama import ollama_client

# Try importing reasoning service
try:
    from services.llm.service import llm_service
    REASONING_AVAILABLE = True
except ImportError as e:
    structlog.get_logger().warning("reasoning_service_unavailable", error=str(e))
    REASONING_AVAILABLE = False

logger = structlog.get_logger()


class LLMCaller:
    """
    Clean LLM abstraction layer with tool support
    
    Responsibilities:
    - Route requests to appropriate LLM backend
    - Handle tool/function calling
    - Execute tool call loops
    - Handle retries and timeouts
    - Provide consistent response format
    """
    
    def __init__(
        self,
        max_retries: int = 2,
        timeout: float = 60.0,
        retry_delay: float = 2.0,
        max_tool_iterations: int = 5  # 🔥 NEW
    ):
        """
        Initialize LLM caller
        
        Args:
            max_retries: Number of retry attempts
            timeout: Request timeout in seconds
            retry_delay: Delay between retries in seconds
            max_tool_iterations: Max tool calling loops (prevent infinite loops)
        """
        self.max_retries = max_retries
        self.timeout = timeout
        self.retry_delay = retry_delay
        self.max_tool_iterations = max_tool_iterations
    
    async def call(
        self,
        user_message: str,
        system_prompt: str,
        history: List[Dict],
        model: str,
        enable_reasoning: bool = False,
        tools: Optional[List[Dict[str, Any]]] = None  # 🔥 NEW
    ) -> Tuple[str, Optional[str], bool, List[Dict[str, Any]]]:
        """
        Call LLM with automatic fallback logic and tool support
        
        Args:
            user_message: User's input message
            system_prompt: System instructions
            history: Conversation history
            model: Model name to use
            enable_reasoning: Whether to use reasoning-enabled LLM
            tools: Optional list of tool schemas for function calling
        
        Returns:
            Tuple of (ai_response, reasoning_text, has_reasoning, tool_calls)
        """
        
        # Try reasoning-enabled LLM first if requested
        if enable_reasoning and REASONING_AVAILABLE:
            result = await self._try_reasoning(
                user_message, history, system_prompt, model
            )
            if result:
                response, reasoning, has_reasoning = result
                return response, reasoning, has_reasoning, []
            
            logger.warning("reasoning_failed_falling_back_to_ollama")
        
        # Use standard Ollama with optional tool support
        if tools:
            # 🔥 NEW: Call with tool support
            return await self._call_with_tools(
                user_message, system_prompt, history, model, tools
            )
        else:
            # Standard call without tools
            response, reasoning, has_reasoning = await self._call_ollama(
                user_message, system_prompt, history, model
            )
            return response, reasoning, has_reasoning, []
    
    async def _try_reasoning(
        self,
        user_message: str,
        history: List[Dict],
        system_prompt: str,
        model: str
    ) -> Optional[Tuple[str, str, bool]]:
        """
        Attempt to use reasoning-enabled LLM
        
        Returns:
            Tuple if successful, None if failed
        """
        try:
            result = await llm_service.chat_with_reasoning(
                user_message=user_message,
                conversation_history=history,
                system_prompt=system_prompt,
                model=model
            )
            
            ai_response = result["output"]
            reasoning_text = result.get("reasoning", "")
            has_reasoning = result.get("has_reasoning", False)
            
            logger.info(
                "reasoning_llm_success",
                has_reasoning=has_reasoning,
                response_length=len(ai_response)
            )
            
            return ai_response, reasoning_text, has_reasoning
            
        except Exception as e:
            logger.error("reasoning_llm_error", error=str(e))
            return None
    
    async def _call_ollama(
        self,
        user_message: str,
        system_prompt: str,
        history: List[Dict],
        model: str
    ) -> Tuple[str, None, bool]:
        """
        Call standard Ollama with retry logic (no tools)
        
        Args:
            user_message: User's message
            system_prompt: System instructions
            history: Conversation history
            model: Model name
        
        Returns:
            Tuple of (response, None, False) - no reasoning
        
        Raises:
            HTTPException: On timeout or repeated failures
        """
        
        # Build message list
        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(history)
        messages.append({"role": "user", "content": user_message})
        
        retry_count = 0
        last_error = None
        
        while retry_count <= self.max_retries:
            try:
                async with asyncio.timeout(self.timeout):
                    response = await ollama_client.chat(
                        model=model,
                        messages=messages
                    )
                    
                    ai_response = response["message"]["content"]
                    
                    logger.info(
                        "ollama_success",
                        model=model,
                        response_length=len(ai_response),
                        retry_count=retry_count
                    )
                    
                    return ai_response, None, False
                    
            except asyncio.TimeoutError as e:
                last_error = e
                retry_count += 1
                logger.warning(
                    "ollama_timeout",
                    retry=retry_count,
                    max_retries=self.max_retries
                )
                
                if retry_count > self.max_retries:
                    raise HTTPException(
                        status_code=504,
                        detail=f"LLM request timed out after {self.timeout}s"
                    )
                
                await asyncio.sleep(self.retry_delay)
                
            except Exception as e:
                last_error = e
                retry_count += 1
                logger.error(
                    "ollama_error",
                    error=str(e),
                    retry=retry_count,
                    max_retries=self.max_retries
                )
                
                if retry_count > self.max_retries:
                    raise HTTPException(
                        status_code=503,
                        detail=f"LLM error: {str(e)}"
                    )
                
                await asyncio.sleep(self.retry_delay)
        
        # Should never reach here, but just in case
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate response: {str(last_error)}"
        )
    
    # ========================================
    # 🔥 NEW: TOOL CALLING IMPLEMENTATION
    # ========================================
    
    async def _call_with_tools(
        self,
        user_message: str,
        system_prompt: str,
        history: List[Dict],
        model: str,
        tools: List[Dict[str, Any]]
    ) -> Tuple[str, None, bool, List[Dict[str, Any]]]:
        """
        Call LLM with tool support - implements agentic loop
        
        Flow:
        1. Call LLM with tools available
        2. If LLM calls a tool:
           a. Execute the tool
           b. Add result to conversation
           c. Call LLM again with result
        3. Repeat until LLM returns final answer (or max iterations)
        
        Args:
            user_message: User's message
            system_prompt: System instructions
            history: Conversation history
            model: Model name
            tools: List of available tool schemas
        
        Returns:
            Tuple of (final_response, None, False, tool_call_history)
        """
        
        # Build initial messages
        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(history)
        messages.append({"role": "user", "content": user_message})
        
        # Add tool instructions to system prompt
        tool_system_message = self._build_tool_system_message(tools)
        messages[0]["content"] += f"\n\n{tool_system_message}"
        
        tool_call_history = []
        iteration = 0
        
        while iteration < self.max_tool_iterations:
            iteration += 1
            
            logger.info(
                "llm_tool_call_iteration",
                iteration=iteration,
                max_iterations=self.max_tool_iterations
            )
            
            try:
                async with asyncio.timeout(self.timeout):
                    response = await ollama_client.chat(
                        model=model,
                        messages=messages
                    )
                    
                    ai_response = response["message"]["content"]
                    
                    # Check if LLM wants to call a tool
                    tool_call = self._parse_tool_call(ai_response)
                    
                    if not tool_call:
                        # No tool call - this is the final answer
                        logger.info(
                            "llm_final_answer",
                            iteration=iteration,
                            response_length=len(ai_response),
                            total_tool_calls=len(tool_call_history)
                        )
                        
                        return ai_response, None, False, tool_call_history
                    
                    # LLM wants to call a tool
                    logger.info(
                        "tool_call_detected",
                        tool=tool_call["name"],
                        iteration=iteration
                    )
                    
                    # Execute the tool (this will be done by plugin_registry)
                    # For now, we return to orchestrator to execute
                    tool_call_history.append(tool_call)
                    
                    # Add assistant's tool call to messages
                    messages.append({
                        "role": "assistant",
                        "content": ai_response
                    })
                    
                    # This will be handled by orchestrator - return for now
                    return ai_response, None, False, tool_call_history
            
            except asyncio.TimeoutError:
                raise HTTPException(
                    status_code=504,
                    detail=f"LLM request timed out after {self.timeout}s"
                )
            
            except Exception as e:
                logger.error("tool_call_error", error=str(e), iteration=iteration)
                raise HTTPException(
                    status_code=503,
                    detail=f"Tool calling error: {str(e)}"
                )
        
        # Max iterations reached
        logger.warning(
            "max_tool_iterations_reached",
            iterations=iteration,
            tool_calls=len(tool_call_history)
        )
        
        return (
            "I apologize, but I reached the maximum number of tool calls. "
            "Please try rephrasing your request.",
            None,
            False,
            tool_call_history
        )
    
    def _build_tool_system_message(self, tools: List[Dict[str, Any]]) -> str:
        """
        Build system message explaining available tools
        
        Args:
            tools: List of tool schemas
        
        Returns:
            System message text
        """
        tool_descriptions = []
        
        for tool in tools:
            func = tool.get("function", {})
            name = func.get("name", "unknown")
            description = func.get("description", "")
            parameters = func.get("parameters", {})
            
            tool_desc = f"\n**{name}**: {description}"
            
            # Add parameter info
            props = parameters.get("properties", {})
            if props:
                tool_desc += "\nParameters:"
                for param_name, param_info in props.items():
                    param_type = param_info.get("type", "")
                    param_desc = param_info.get("description", "")
                    tool_desc += f"\n  - {param_name} ({param_type}): {param_desc}"
            
            tool_descriptions.append(tool_desc)
        
        # 🔥 FIXED: Simpler instruction without XML tags
        return f"""
🛠️ AVAILABLE TOOLS:
You have access to the following tools:
{''.join(tool_descriptions)}

TO USE A TOOL - Respond with ONLY a JSON code block:
```json
{{
  "tool": "tool_name",
  "arguments": {{
    "query": "your search query here"
  }}
}}
```

IMPORTANT: 
- If you need to use a tool, respond ONLY with the JSON (nothing else)
- After receiving tool results, provide your final answer in plain text
- Do NOT use <thinking> or <answer> tags when tools are available
"""
    
    def _parse_tool_call(self, response: str) -> Optional[Dict[str, Any]]:
        """
        Parse tool call from LLM response
        
        Looks for JSON blocks like:
        ```json
        {
          "tool": "search_web",
          "arguments": {"query": "..."}
        }
        ```
        
        Args:
            response: LLM response text
        
        Returns:
            Tool call dict or None if no tool call found
        """
        try:
            # Look for JSON code blocks
            if "```json" in response:
                # Extract JSON from code block
                start = response.find("```json") + 7
                end = response.find("```", start)
                json_text = response[start:end].strip()
                
                tool_call = json.loads(json_text)
                
                # Validate structure
                if "tool" in tool_call and "arguments" in tool_call:
                    return {
                        "name": tool_call["tool"],
                        "arguments": tool_call["arguments"]
                    }
            
            # Try to parse entire response as JSON
            tool_call = json.loads(response)
            if "tool" in tool_call and "arguments" in tool_call:
                return {
                    "name": tool_call["tool"],
                    "arguments": tool_call["arguments"]
                }
        
        except (json.JSONDecodeError, KeyError, ValueError):
            pass
        
        return None
    
    def is_reasoning_available(self) -> bool:
        """Check if reasoning-enabled LLM is available"""
        return REASONING_AVAILABLE