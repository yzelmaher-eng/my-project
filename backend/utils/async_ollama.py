"""
Async Ollama Client Wrapper
Replaces blocking ollama.chat() with non-blocking httpx calls
"""

import httpx
from typing import List, Dict, Optional, AsyncGenerator
import structlog
import json

logger = structlog.get_logger()

class AsyncOllamaClient:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.timeout = httpx.Timeout(60.0, connect=10.0)
    
    async def chat(
        self, 
        model: str,
        messages: List[Dict[str, str]],
        stream: bool = False,
        options: Optional[Dict] = None
    ) -> Dict:
        """
        Non-blocking chat completion
        
        Args:
            model: Model name (e.g., "llama3.1:latest")
            messages: List of message dicts with 'role' and 'content'
            stream: If True, returns async generator
            options: Additional model options
        
        Returns:
            Response dict with 'message' key containing response
        """
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": model,
            "messages": messages,
            "stream": stream
        }
        
        if options:
            payload["options"] = options
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                logger.info(
                    "ollama_request",
                    model=model,
                    message_count=len(messages),
                    stream=stream
                )
                
                response = await client.post(url, json=payload)
                response.raise_for_status()
                
                if stream:
                    return self._stream_response(response)
                
                result = response.json()
                
                logger.info(
                    "ollama_response",
                    model=model,
                    response_length=len(result.get("message", {}).get("content", ""))
                )
                
                return result
                
        except httpx.TimeoutException as e:
            logger.error("ollama_timeout", model=model, error=str(e))
            raise TimeoutError(f"Ollama request timed out for model {model}")
        
        except httpx.HTTPStatusError as e:
            logger.error("ollama_http_error", status=e.response.status_code, error=str(e))
            raise ConnectionError(f"Ollama HTTP error: {e.response.status_code}")
        
        except Exception as e:
            logger.error("ollama_error", error=str(e), error_type=type(e).__name__)
            raise RuntimeError(f"Ollama error: {str(e)}")
    
    async def embeddings(self, model: str, prompt: str) -> Dict:
        """
        Non-blocking embeddings generation
        
        Args:
            model: Embedding model name
            prompt: Text to embed
        
        Returns:
            Dict with 'embedding' key containing vector
        """
        url = f"{self.base_url}/api/embeddings"
        payload = {
            "model": model,
            "prompt": prompt
        }
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                logger.debug("ollama_embedding_request", model=model, text_length=len(prompt))
                
                response = await client.post(url, json=payload)
                response.raise_for_status()
                result = response.json()
                
                logger.debug(
                    "ollama_embedding_response",
                    model=model,
                    embedding_dim=len(result.get("embedding", []))
                )
                
                return result
                
        except Exception as e:
            logger.error("ollama_embedding_error", error=str(e))
            raise RuntimeError(f"Ollama embedding error: {str(e)}")
    
    async def list_models(self) -> Dict:
        """Get list of available models"""
        url = f"{self.base_url}/api/tags"
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(url)
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error("ollama_list_models_error", error=str(e))
            raise RuntimeError(f"Failed to list models: {str(e)}")
    
    async def health_check(self) -> bool:
        """Check if Ollama is reachable"""
        try:
            async with httpx.AsyncClient(timeout=httpx.Timeout(5.0)) as client:
                response = await client.get(f"{self.base_url}/api/tags")
                return response.status_code == 200
        except:
            return False

# Global async client instance
ollama_client = AsyncOllamaClient()