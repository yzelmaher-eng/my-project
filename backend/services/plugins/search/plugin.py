"""
Search Plugin - Web search capability
Supports multiple search engines
"""

from typing import Dict, Any, List, Optional
import structlog
from ..base import ToolPlugin

logger = structlog.get_logger()


class SearchPlugin(ToolPlugin):
    """
    Web search plugin with multiple engine support
    
    Supports:
    - DuckDuckGo (free, no API key)
    - Google (requires API key)
    - Brave Search (requires API key)
    - Serper (requires API key)
    """
    
    def __init__(self, default_engine: str = "duckduckgo"):
        super().__init__()
        self.default_engine = default_engine
        self.engines = {}
        self._load_engines()
    
    def _load_engines(self):
        """Load available search engines"""
        try:
            from .engines.duckduckgo import DuckDuckGoEngine
            self.engines["duckduckgo"] = DuckDuckGoEngine()
            logger.info("loaded_search_engine", engine="duckduckgo")
        except ImportError as e:
            logger.warning("duckduckgo_engine_unavailable", error=str(e))
        
        try:
            from .engines.google import GoogleEngine
            self.engines["google"] = GoogleEngine()
            logger.info("loaded_search_engine", engine="google")
        except ImportError as e:
            logger.debug("google_engine_unavailable", error=str(e))
        
        try:
            from .engines.brave import BraveEngine
            self.engines["brave"] = BraveEngine()
            logger.info("loaded_search_engine", engine="brave")
        except ImportError as e:
            logger.debug("brave_engine_unavailable", error=str(e))
        
        try:
            from .engines.serper import SerperEngine
            self.engines["serper"] = SerperEngine()
            logger.info("loaded_search_engine", engine="serper")
        except ImportError as e:
            logger.debug("serper_engine_unavailable", error=str(e))
    
    @property
    def name(self) -> str:
        return "search"
    
    @property
    def description(self) -> str:
        return "Search the web for information using various search engines"
    
    @property
    def version(self) -> str:
        return "1.0.0"
    
    @property
    def tool_schema(self) -> Dict[str, Any]:
        """OpenAI-style tool schema for LLM function calling"""
        return {
            "type": "function",
            "function": {
                "name": "search_web",
                "description": (
                    "Search the web for current information, news, facts, or any "
                    "online content. Use this when you need up-to-date information "
                    "or information beyond your knowledge cutoff."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "The search query"
                        },
                        "num_results": {
                            "type": "integer",
                            "description": "Number of results to return (default: 5)",
                            "default": 5
                        },
                        "engine": {
                            "type": "string",
                            "description": "Search engine to use",
                            "enum": list(self.engines.keys()),
                            "default": self.default_engine
                        }
                    },
                    "required": ["query"]
                }
            }
        }
    
    async def execute(
        self,
        query: str,
        num_results: int = 5,
        engine: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute web search
        
        Args:
            query: Search query
            num_results: Number of results to return
            engine: Search engine to use (defaults to default_engine)
        
        Returns:
            {
                'success': bool,
                'data': {
                    'query': str,
                    'results': List[Dict],
                    'engine': str
                },
                'error': Optional[str]
            }
        """
        engine_name = engine or self.default_engine
        
        # Get search engine
        search_engine = self.engines.get(engine_name)
        
        if not search_engine:
            return {
                "success": False,
                "error": f"Search engine '{engine_name}' not available. "
                        f"Available engines: {list(self.engines.keys())}"
            }
        
        try:
            logger.info(
                "executing_search",
                query=query,
                engine=engine_name,
                num_results=num_results
            )
            
            # Execute search
            results = await search_engine.search(query, num_results=num_results)
            
            logger.info(
                "search_completed",
                query=query,
                engine=engine_name,
                results_count=len(results)
            )
            
            return {
                "success": True,
                "data": {
                    "query": query,
                    "results": results,
                    "engine": engine_name,
                    "count": len(results)
                }
            }
        
        except Exception as e:
            logger.error(
                "search_failed",
                query=query,
                engine=engine_name,
                error=str(e),
                exc_info=True
            )
            
            return {
                "success": False,
                "error": f"Search failed: {str(e)}"
            }
    
    def get_available_engines(self) -> List[str]:
        """Get list of available search engines"""
        return list(self.engines.keys())
    
    def set_default_engine(self, engine: str) -> bool:
        """Set default search engine"""
        if engine in self.engines:
            self.default_engine = engine
            logger.info("default_search_engine_changed", engine=engine)
            return True
        return False
    
    async def initialize(self) -> bool:
        """Initialize all search engines"""
        logger.info("initializing_search_plugin")
        
        for engine_name, engine in self.engines.items():
            try:
                if hasattr(engine, 'initialize'):
                    await engine.initialize()
            except Exception as e:
                logger.error(
                    "engine_init_failed",
                    engine=engine_name,
                    error=str(e)
                )
        
        return len(self.engines) > 0