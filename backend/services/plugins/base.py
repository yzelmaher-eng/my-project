"""
Base Plugin System
All plugins inherit from this base class
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import structlog

logger = structlog.get_logger()


class Plugin(ABC):
    """
    Base class for all plugins
    
    Every plugin must implement:
    - name: Unique plugin identifier
    - description: What the plugin does
    - execute: Main plugin functionality
    """
    
    def __init__(self):
        self.enabled = True
        self.logger = structlog.get_logger(name=self.name)
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Unique plugin name (e.g., 'search', 'email')"""
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable description of what plugin does"""
        pass
    
    @property
    @abstractmethod
    def version(self) -> str:
        """Plugin version (e.g., '1.0.0')"""
        pass
    
    @abstractmethod
    async def execute(self, query: str, **kwargs) -> Dict[str, Any]:
        """
        Main plugin execution
        
        Args:
            query: User query or command
            **kwargs: Additional plugin-specific parameters
        
        Returns:
            Dictionary with results:
            {
                'success': bool,
                'data': Any,
                'error': Optional[str]
            }
        """
        pass
    
    async def initialize(self) -> bool:
        """
        Optional: Initialize plugin (load models, connect APIs, etc.)
        Called when plugin is first loaded
        
        Returns:
            True if initialization succeeded
        """
        self.logger.info("plugin_initialized", plugin=self.name)
        return True
    
    async def cleanup(self) -> bool:
        """
        Optional: Cleanup plugin resources
        Called when plugin is unloaded or system shuts down
        
        Returns:
            True if cleanup succeeded
        """
        self.logger.info("plugin_cleanup", plugin=self.name)
        return True
    
    def enable(self):
        """Enable this plugin"""
        self.enabled = True
        self.logger.info("plugin_enabled", plugin=self.name)
    
    def disable(self):
        """Disable this plugin"""
        self.enabled = False
        self.logger.info("plugin_disabled", plugin=self.name)
    
    def is_enabled(self) -> bool:
        """Check if plugin is enabled"""
        return self.enabled
    
    def get_info(self) -> Dict[str, Any]:
        """Get plugin metadata"""
        return {
            "name": self.name,
            "description": self.description,
            "version": self.version,
            "enabled": self.enabled
        }
    
    def get_config_schema(self) -> Optional[Dict[str, Any]]:
        """
        Optional: Define configuration schema for this plugin
        
        Returns:
            JSON schema for plugin configuration
        """
        return None
    
    def validate_config(self, config: Dict[str, Any]) -> bool:
        """
        Optional: Validate plugin configuration
        
        Args:
            config: Configuration dictionary
        
        Returns:
            True if configuration is valid
        """
        return True


class ToolPlugin(Plugin):
    """
    Base class for tool plugins (search, calculator, etc.)
    These plugins provide tools that can be called by agents
    """
    
    @property
    @abstractmethod
    def tool_schema(self) -> Dict[str, Any]:
        """
        OpenAI-style tool schema for LLM function calling
        
        Returns:
            {
                'type': 'function',
                'function': {
                    'name': 'search_web',
                    'description': 'Search the web...',
                    'parameters': {...}
                }
            }
        """
        pass
    
    async def call_as_tool(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """
        Call plugin as a tool (for LLM function calling)
        
        Args:
            arguments: Arguments from LLM function call
        
        Returns:
            Tool execution results
        """
        query = arguments.get("query", "")
        return await self.execute(query, **arguments)


class IntegrationPlugin(Plugin):
    """
    Base class for integration plugins (email, calendar, etc.)
    These plugins integrate with external services
    """
    
    @property
    @abstractmethod
    def requires_auth(self) -> bool:
        """Whether this plugin requires authentication"""
        pass
    
    @abstractmethod
    async def authenticate(self, credentials: Dict[str, str]) -> bool:
        """
        Authenticate with external service
        
        Args:
            credentials: Authentication credentials
        
        Returns:
            True if authentication succeeded
        """
        pass
    
    @abstractmethod
    async def test_connection(self) -> bool:
        """
        Test connection to external service
        
        Returns:
            True if connection is working
        """
        pass