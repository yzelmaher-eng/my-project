"""
LLM Service (Orchestrator)
Coordinates prompt building, API calls, and response parsing
"""

from typing import Optional, Dict, Any, List
import structlog
from services.llm.client import llm_client
from services.llm.prompt_builder import prompt_builder
from services.llm.response_parser import response_parser

logger = structlog.get_logger()


class LLMService:
    """
    High-level LLM service that orchestrates reasoning-capable interactions.
    Thin coordination layer over specialized components.
    """
    
    def __init__(
        self,
        model: Optional[str] = None,
        temperature: float = 0.7,
        timeout: int = 120
    ):
        """
        Initialize the LLM service.
        
        Args:
            model: Default model name
            temperature: Sampling temperature
            timeout: Request timeout in seconds
        """
        self.model = model
        self.temperature = temperature
        self.timeout = timeout
    
    async def chat_with_reasoning(
        self,
        user_message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        system_prompt: Optional[str] = None,
        model: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send a message and get response with reasoning.
        
        Args:
            user_message: The user's input
            conversation_history: Previous messages in conversation
            system_prompt: Optional system prompt
            model: Model to use (overrides instance model)
            
        Returns:
            Dict with 'reasoning', 'output', 'full_response', and metadata
        """
        # Step 1: Build prompt with reasoning instructions
        messages = prompt_builder.build_messages(
            user_message=user_message,
            system_prompt=system_prompt,
            conversation_history=conversation_history,
            enable_reasoning=True
        )
        
        # Step 2: Call LLM
        model_to_use = model or self.model
        response = await llm_client.chat(
            messages=messages,
            model=model_to_use,
            temperature=self.temperature,
            timeout=self.timeout
        )
        
        # Step 3: Handle errors
        if not response.get("success"):
            return self._create_error_result(
                error_type=response.get("error", "unknown"),
                error_message=response.get("error_message", "Unknown error"),
                model=response.get("model", model_to_use)
            )
        
        # Step 4: Parse response
        full_response = response.get("content", "")
        reasoning_text, output_text = response_parser.parse(full_response)
        
        # Step 5: Validate and return
        is_valid = response_parser.validate_response(reasoning_text, output_text)
        
        result = {
            "reasoning": reasoning_text,
            "output": output_text,
            "full_response": full_response,
            "model": response.get("model", model_to_use),
            "has_reasoning": bool(reasoning_text),
            "is_valid": is_valid
        }
        
        logger.info(
            "reasoning_complete",
            model=result["model"],
            has_reasoning=result["has_reasoning"],
            output_length=len(output_text)
        )
        
        return result
    
    async def chat_simple(
        self,
        user_message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        system_prompt: Optional[str] = None,
        model: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Simple chat without reasoning (faster for basic interactions).
        
        Args:
            user_message: The user's input
            conversation_history: Previous messages
            system_prompt: Optional system prompt
            model: Model to use
            
        Returns:
            Dict with 'output' and metadata
        """
        # Build messages without reasoning template
        messages = prompt_builder.build_messages(
            user_message=user_message,
            system_prompt=system_prompt,
            conversation_history=conversation_history,
            enable_reasoning=False
        )
        
        model_to_use = model or self.model
        response = await llm_client.chat(
            messages=messages,
            model=model_to_use,
            temperature=self.temperature,
            timeout=self.timeout
        )
        
        if not response.get("success"):
            return self._create_error_result(
                error_type=response.get("error", "unknown"),
                error_message=response.get("error_message", "Unknown error"),
                model=response.get("model", model_to_use)
            )
        
        return {
            "output": response.get("content", ""),
            "model": response.get("model", model_to_use),
            "has_reasoning": False
        }
    
    def _create_error_result(
        self,
        error_type: str,
        error_message: str,
        model: str
    ) -> Dict[str, Any]:
        """
        Create standardized error result.
        
        Args:
            error_type: Type of error (timeout, api_error, etc.)
            error_message: Human-readable error message
            model: Model that was used
            
        Returns:
            Error result dict
        """
        return {
            "reasoning": "",
            "output": f"Error: {error_message}",
            "full_response": "",
            "model": model,
            "has_reasoning": False,
            "error": error_type,
            "error_message": error_message
        }


# Global service instance
llm_service = LLMService()