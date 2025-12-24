"""
Plugins API - Manage and execute plugins
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
import structlog

from services.plugins import plugin_registry

logger = structlog.get_logger()
router = APIRouter()


class PluginExecuteRequest(BaseModel):
    """Request to execute a plugin"""
    plugin_name: str
    query: str
    parameters: Optional[Dict[str, Any]] = {}


class PluginToggleRequest(BaseModel):
    """Request to enable/disable a plugin"""
    plugin_name: str
    enabled: bool


# ============================================
# GET ALL PLUGINS
# ============================================
@router.get("/api/plugins")
async def list_plugins():
    """
    Get list of all registered plugins
    
    Returns:
        List of plugin metadata (name, description, enabled status)
    """
    try:
        plugins_info = plugin_registry.get_plugins_info()
        
        return {
            "success": True,
            "plugins": plugins_info,
            "count": len(plugins_info)
        }
    
    except Exception as e:
        logger.error("list_plugins_error", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


# ============================================
# GET PLUGIN INFO
# ============================================
@router.get("/api/plugins/{plugin_name}")
async def get_plugin_info(plugin_name: str):
    """
    Get detailed information about a specific plugin
    
    Args:
        plugin_name: Name of the plugin
    
    Returns:
        Plugin metadata and capabilities
    """
    try:
        plugin = plugin_registry.get_plugin(plugin_name)
        
        if not plugin:
            raise HTTPException(
                status_code=404,
                detail=f"Plugin '{plugin_name}' not found"
            )
        
        return {
            "success": True,
            "plugin": plugin.get_info()
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error("get_plugin_info_error", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


# ============================================
# EXECUTE PLUGIN
# ============================================
@router.post("/api/plugins/execute")
async def execute_plugin(request: PluginExecuteRequest):
    """
    Execute a plugin
    
    Args:
        request: Plugin execution request
    
    Returns:
        Plugin execution results
    """
    try:
        result = await plugin_registry.execute_plugin(
            plugin_name=request.plugin_name,
            query=request.query,
            **request.parameters
        )
        
        return result
    
    except Exception as e:
        logger.error(
            "execute_plugin_error",
            plugin=request.plugin_name,
            error=str(e)
        )
        raise HTTPException(status_code=500, detail=str(e))


# ============================================
# TOGGLE PLUGIN (ENABLE/DISABLE)
# ============================================
@router.post("/api/plugins/toggle")
async def toggle_plugin(request: PluginToggleRequest):
    """
    Enable or disable a plugin
    
    Args:
        request: Plugin toggle request
    
    Returns:
        Success status
    """
    try:
        if request.enabled:
            success = plugin_registry.enable_plugin(request.plugin_name)
        else:
            success = plugin_registry.disable_plugin(request.plugin_name)
        
        if not success:
            raise HTTPException(
                status_code=404,
                detail=f"Plugin '{request.plugin_name}' not found"
            )
        
        return {
            "success": True,
            "plugin": request.plugin_name,
            "enabled": request.enabled
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error("toggle_plugin_error", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


# ============================================
# GET TOOL SCHEMAS (FOR LLM FUNCTION CALLING)
# ============================================
@router.get("/api/plugins/tools/schemas")
async def get_tool_schemas():
    """
    Get OpenAI-style tool schemas for all tool plugins
    Used by LLMs for function calling
    
    Returns:
        List of tool schemas
    """
    try:
        schemas = plugin_registry.get_tool_schemas()
        
        return {
            "success": True,
            "schemas": schemas,
            "count": len(schemas)
        }
    
    except Exception as e:
        logger.error("get_tool_schemas_error", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


# ============================================
# SEARCH SHORTCUT (Convenience endpoint)
# ============================================
@router.get("/api/search")
async def search_web(
    q: str,
    num_results: int = 5,
    engine: Optional[str] = None
):
    """
    Quick web search endpoint
    
    Args:
        q: Search query
        num_results: Number of results (default: 5)
        engine: Search engine to use (default: duckduckgo)
    
    Returns:
        Search results
    """
    try:
        params = {"num_results": num_results}
        if engine:
            params["engine"] = engine
        
        result = await plugin_registry.execute_plugin(
            plugin_name="search",
            query=q,
            **params
        )
        
        return result
    
    except Exception as e:
        logger.error("search_web_error", query=q, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))