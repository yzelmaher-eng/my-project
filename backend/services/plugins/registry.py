"""
Plugin Registry - Manages all plugins
Central registry for loading, enabling, disabling plugins
"""

from typing import Dict, List, Optional, Any
import structlog
from .base import Plugin, ToolPlugin, IntegrationPlugin

logger = structlog.get_logger()


class PluginRegistry:
    """
    Central plugin management system
    
    Responsibilities:
    - Load/unload plugins
    - Enable/disable plugins
    - Execute plugin commands
    - Provide plugin info to LLMs
    """
    
    def __init__(self):
        self._plugins: Dict[str, Plugin] = {}
        self._initialized = False
    
    async def initialize(self):
        """Initialize all registered plugins"""
        if self._initialized:
            return
        
        logger.info("initializing_plugin_registry")
        
        for name, plugin in self._plugins.items():
            try:
                success = await plugin.initialize()
                if success:
                    logger.info("plugin_initialized", plugin=name)
                else:
                    logger.warning("plugin_init_failed", plugin=name)
            except Exception as e:
                logger.error("plugin_init_error", plugin=name, error=str(e))
        
        self._initialized = True
    
    def register(self, plugin: Plugin):
        """
        Register a new plugin
        
        Args:
            plugin: Plugin instance to register
        """
        if plugin.name in self._plugins:
            logger.warning("plugin_already_registered", plugin=plugin.name)
            return
        
        self._plugins[plugin.name] = plugin
        logger.info("plugin_registered", plugin=plugin.name, version=plugin.version)
    
    def unregister(self, plugin_name: str) -> bool:
        """
        Unregister a plugin
        
        Args:
            plugin_name: Name of plugin to unregister
        
        Returns:
            True if plugin was unregistered
        """
        if plugin_name not in self._plugins:
            return False
        
        del self._plugins[plugin_name]
        logger.info("plugin_unregistered", plugin=plugin_name)
        return True
    
    def get_plugin(self, plugin_name: str) -> Optional[Plugin]:
        """
        Get plugin by name
        
        Args:
            plugin_name: Name of plugin
        
        Returns:
            Plugin instance or None if not found
        """
        return self._plugins.get(plugin_name)
    
    def get_all_plugins(self) -> List[Plugin]:
        """Get list of all registered plugins"""
        return list(self._plugins.values())
    
    def get_enabled_plugins(self) -> List[Plugin]:
        """Get list of enabled plugins"""
        return [p for p in self._plugins.values() if p.is_enabled()]
    
    def get_tool_plugins(self) -> List[ToolPlugin]:
        """Get all tool plugins (for LLM function calling)"""
        return [
            p for p in self._plugins.values()
            if isinstance(p, ToolPlugin) and p.is_enabled()
        ]
    
    def enable_plugin(self, plugin_name: str) -> bool:
        """Enable a plugin"""
        plugin = self.get_plugin(plugin_name)
        if plugin:
            plugin.enable()
            return True
        return False
    
    def disable_plugin(self, plugin_name: str) -> bool:
        """Disable a plugin"""
        plugin = self.get_plugin(plugin_name)
        if plugin:
            plugin.disable()
            return True
        return False
    
    async def execute_plugin(
        self,
        plugin_name: str,
        query: str,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute a plugin
        
        Args:
            plugin_name: Name of plugin to execute
            query: User query
            **kwargs: Additional parameters
        
        Returns:
            Plugin execution results
        """
        plugin = self.get_plugin(plugin_name)
        
        if not plugin:
            return {
                "success": False,
                "error": f"Plugin '{plugin_name}' not found"
            }
        
        if not plugin.is_enabled():
            return {
                "success": False,
                "error": f"Plugin '{plugin_name}' is disabled"
            }
        
        try:
            result = await plugin.execute(query, **kwargs)
            logger.info(
                "plugin_executed",
                plugin=plugin_name,
                success=result.get("success", False)
            )
            return result
        
        except Exception as e:
            logger.error(
                "plugin_execution_error",
                plugin=plugin_name,
                error=str(e),
                exc_info=True
            )
            return {
                "success": False,
                "error": f"Plugin execution failed: {str(e)}"
            }
    
    def get_plugins_info(self) -> List[Dict[str, Any]]:
        """
        Get information about all plugins
        
        Returns:
            List of plugin metadata
        """
        return [plugin.get_info() for plugin in self._plugins.values()]
    
    def get_tool_schemas(self) -> List[Dict[str, Any]]:
        """
        Get OpenAI-style tool schemas for all tool plugins
        Used for LLM function calling
        
        Returns:
            List of tool schemas
        """
        schemas = []
        for plugin in self.get_tool_plugins():
            try:
                schemas.append(plugin.tool_schema)
            except Exception as e:
                logger.error(
                    "failed_to_get_tool_schema",
                    plugin=plugin.name,
                    error=str(e)
                )
        return schemas
    
    async def cleanup(self):
        """Cleanup all plugins"""
        logger.info("cleaning_up_plugins")
        
        for name, plugin in self._plugins.items():
            try:
                await plugin.cleanup()
                logger.info("plugin_cleaned_up", plugin=name)
            except Exception as e:
                logger.error("plugin_cleanup_error", plugin=name, error=str(e))


# Global registry instance
plugin_registry = PluginRegistry()