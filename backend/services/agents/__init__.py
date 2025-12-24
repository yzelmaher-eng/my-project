"""
Agents Module - Multi-agent system

All agent-related functionality:
- Agent lifecycle management
- Agent memory and state
- Agent registry and discovery
- Performance metrics
- Tool execution
"""

# Import all agent functionality for easy access
try:
    from .manager import AgentManager
except ImportError:
    pass

try:
    from .lifecycle import *
except ImportError:
    pass

try:
    from .memory import *
except ImportError:
    pass

try:
    from .metrics import *
except ImportError:
    pass

try:
    from .models import *
except ImportError:
    pass

try:
    from .registry import *
except ImportError:
    pass

try:
    from .storage import *
except ImportError:
    pass

try:
    from .tools import agent_tools
except ImportError:
    pass

__all__ = [
    "AgentManager",
    "agent_tools",
]