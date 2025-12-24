"""
LLM Client
Handles direct communication with Ollama API
"""

import asyncio
from typing import Dict, Any, List, Optional
import structlog
from utils.async_ollama import ollama_client

logger = structlog.get_logger()


class LLMClient:
    """
    Low-level client for Ollama API communication.
    Handles timeouts, errors, and model defaults.
    """
    
    DEFAULT_MODEL = "qwen2.5-coder:1.5b-cloud"
    DEFAULT_TEMPERATURE = 0.7
    DEFAULT_TIMEOUT = 120
    
    def __init__(
        self,
        model: Optional[str] = None,
        temperature: float = DEFAULT_TEMPERATURE,
        timeout: int = DEFAULT_TIMEOUT
    ):
        """
        Initialize the LLM client.
        
        Args:
            model: Default model name
            temperature: Sampling temperature
            timeout: Request timeout in seconds
        """
        self.model = model or self.DEFAULT_MODEL
        self.temperature = temperature
        self.timeout = timeout
    
    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        timeout: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Send chat request to Ollama.
        
        Args:
            messages: List of message dicts with role and content
            model: Model to use (overrides default)
            temperature: Temperature to use (overrides default)
            timeout: Timeout in seconds (overrides default)
            
        Returns:
            Dict with response data or error information
        """
        model_to_use = model or self.model
        temp_to_use = temperature if temperature is not None else self.temperature
        timeout_to_use = timeout or self.timeout
        
        logger.info(
            "llm_request",
            model=model_to_use,
            message_count=len(messages),
            temperature=temp_to_use
        )
        
        try:
            async with asyncio.timeout(timeout_to_use):
                response = await ollama_client.chat(
                    model=model_to_use,
                    messages=messages,
                    options={
                        "temperature": temp_to_use
                    }
                )
            
            content = response.get("message", {}).get("content", "")
            
            logger.info(
                "llm_response",
                model=model_to_use,
                content_length=len(content)
            )
            
            return {
                "success": True,
                "content": content,
                "model": model_to_use,
                "raw_response": response
            }
            
        except asyncio.TimeoutError:
            logger.error(
                "llm_timeout",
                model=model_to_use,
                timeout=timeout_to_use
            )
            return {
                "success": False,
                "error": "timeout",
                "error_message": f"Request timed out after {timeout_to_use} seconds",
                "model": model_to_use
            }
            
        except Exception as e:
            logger.error(
                "llm_error",
                model=model_to_use,
                error=str(e),
                error_type=type(e).__name__
            )
            return {
                "success": False,
                "error": "api_error",
                "error_message": str(e),
                "model": model_to_use
            }
    
    async def chat_stream(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: Optional[float] = None
    ):
        """
        Stream chat response from Ollama.
        
        Args:
            messages: List of message dicts
            model: Model to use (overrides default)
            temperature: Temperature to use (overrides default)
            
        Yields:
            Chunks of response content
        """
        model_to_use = model or self.model
        temp_to_use = temperature if temperature is not None else self.temperature
        
        logger.info(
            "llm_stream_request",
            model=model_to_use,
            message_count=len(messages)
        )
        
        try:
            async for chunk in ollama_client.chat_stream(
                model=model_to_use,
                messages=messages,
                options={
                    "temperature": temp_to_use
                }
            ):
                content = chunk.get("message", {}).get("content", "")
                if content:
                    yield {
                        "success": True,
                        "content": content,
                        "done": chunk.get("done", False)
                    }
            
            logger.info("llm_stream_complete", model=model_to_use)
            
        except Exception as e:
            logger.error(
                "llm_stream_error",
                model=model_to_use,
                error=str(e)
            )
            yield {
                "success": False,
                "error": "stream_error",
                "error_message": str(e)
            }
    
    def get_model(self) -> str:
        """Get current default model."""
        return self.model
    
    def set_model(self, model: str):
        """Set default model."""
        self.model = model
        logger.info("model_changed", new_model=model)


# Global client instance
llm_client = LLMClient()