"""
DuckDuckGo Search Engine
Free, no API key required
"""

from typing import List, Dict, Any
import structlog

logger = structlog.get_logger()


class DuckDuckGoEngine:
    """
    DuckDuckGo search implementation
    Uses duckduckgo-search library (no API key needed!)
    """
    
    def __init__(self):
        self.name = "duckduckgo"
        self._client = None
    
    async def initialize(self):
        """Initialize DuckDuckGo client"""
        try:
            from duckduckgo_search import DDGS
            self._client = DDGS()
            logger.info("duckduckgo_engine_initialized")
        except ImportError:
            logger.error(
                "duckduckgo_import_failed",
                message="Install with: pip install duckduckgo-search"
            )
            raise
    
    async def search(
        self,
        query: str,
        num_results: int = 5,
        **kwargs
    ) -> List[Dict[str, Any]]:
        """
        Search DuckDuckGo
        
        Args:
            query: Search query
            num_results: Number of results to return
        
        Returns:
            List of search results
        """
        if not self._client:
            await self.initialize()
        
        try:
            # DuckDuckGo text search
            results = []
            
            # Execute search
            search_results = self._client.text(
                keywords=query,
                max_results=num_results
            )
            
            # Format results
            for idx, result in enumerate(search_results):
                results.append({
                    "title": result.get("title", ""),
                    "url": result.get("href", ""),
                    "snippet": result.get("body", ""),
                    "position": idx + 1,
                    "source": "duckduckgo"
                })
            
            logger.info(
                "duckduckgo_search_completed",
                query=query,
                results_count=len(results)
            )
            
            return results
        
        except Exception as e:
            logger.error(
                "duckduckgo_search_failed",
                query=query,
                error=str(e),
                exc_info=True
            )
            return []