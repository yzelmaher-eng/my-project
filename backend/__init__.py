"""
Plugins Module - Extensible plugin system

All plugins are loaded and managed here.
Plugins provide additional capabilities like search, email, calendar, etc.
"""

from .base import Plugin, ToolPlugin, IntegrationPlugin
from .registry import PluginRegistry, plugin_registry

# Auto-load available plugins
def load_plugins():
    """Load all available plugins"""
    
    # Load search plugin
    try:
        from .search.plugin import SearchPlugin
        search = SearchPlugin()
        plugin_registry.register(search)
    except ImportError as e:
        import structlog
        structlog.get_logger().warning("search_plugin_unavailable", error=str(e))
    
    # Future plugins can be loaded here
    # try:
    #     from .email.plugin import EmailPlugin
    #     email = EmailPlugin()
    #     plugin_registry.register(email)
    # except ImportError:
    #     pass


# Load plugins on import
load_plugins()

__all__ = [
    "Plugin",
    "ToolPlugin",
    "IntegrationPlugin",
    "PluginRegistry",
    "plugin_registry",
]