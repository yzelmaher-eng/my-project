"""
Code Module - Code execution system

All code execution functionality:
- Python code execution
- Docker containerization
- Sandboxed environments
- Security measures
"""

try:
    from .executor import CodeExecutor
except ImportError:
    pass

try:
    from .docker import *
except ImportError:
    pass

__all__ = [
    "CodeExecutor",
]