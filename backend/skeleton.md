# Project Skeleton: backend (Minimal View)


## 💻 CLI Usage

```bash
# Analyze a project
clp analyze /path/to/project

# Choose detail level
clp analyze /path/to/project --detail-level minimal  # Fast agent navigation
clp analyze /path/to/project --detail-level standard # Balanced (default)
clp analyze /path/to/project --detail-level deep     # Full analysis

# Other options
--output FORMAT          # json or markdown (default: markdown)
--preserve-docstrings    # Keep docstrings in skeleton
--extract-attributes     # Show class attributes from __init__
--extract-tool-calls     # Detect subprocess/API calls
--max-depth N            # Directory recursion depth
--verbose                # Debug output
```

## 🎯 Quick Decision Guide

**I want to...**

**Add TypeScript support**
→ `analyzers/javascript_analyzer.py + core.py (supported_extensions)`

**Change output format**
→ `formatters/markdown.py or formatters/json_output.py`

**Add new CLI command**
→ `cli.py (_setup_parser + _handle_<command>)`

**Modify analysis logic**
→ `services\llm\response_parser.py`

**Change file scanning**
→ `core.py (analyze_project, _scan_directory)`

**Add new analyzer**
→ `Create analyzers/<lang>_analyzer.py + update core.py`


## 🔀 Language Support & Routing

**Supported Extensions:**
```
.py          → PythonAnalyzer    (clp/analyzers/python_analyzer.py)
.js, .jsx    → JavaScriptAnalyzer (clp/analyzers/javascript_analyzer.py)
.ts, .tsx    → JavaScriptAnalyzer (clp/analyzers/javascript_analyzer.py)
.mjs, .cjs   → JavaScriptAnalyzer (clp/analyzers/javascript_analyzer.py)
```

**To add new language support:**
1. Create `clp/analyzers/<language>_analyzer.py`
2. Add extension to `CLPCore.supported_extensions` in `clp/core.py`
3. Add routing logic in `CLPCore._analyze_file()`

## 🏗️ Architecture Overview

**Entry Points:**
- `main.py` - Parses CLI args, routes commands
- `services\llm\client.py` - Parses CLI args, routes commands

**Analyzers:**
- `services\llm\response_parser.py` - Extracts code structure per language

**Utilities:**
- `api\agents.py` - Helper functions
- `api\chat.py` - Helper functions
- `api\chat_context.py` - Helper functions
- `api\chat_file_processor.py` - Helper functions
- `api\chat_handlers.py` - Helper functions
- `api\chat_models.py` - Helper functions
- `api\chat_rag_saver.py` - Helper functions
- `api\code.py` - Helper functions
- `api\memory.py` - Helper functions
- `api\packages.py` - Helper functions
- `api\plugins.py` - Helper functions
- `api\rag.py` - Helper functions
- `api\system.py` - Helper functions
- `api\tts.py` - Helper functions
- `api\__init__.py` - Helper functions
- `app_factory.py` - Helper functions
- `app_lifespan.py` - Helper functions
- `app_middleware.py` - Helper functions
- `app_routes.py` - Helper functions
- `middleware\error_handler.py` - Helper functions
- `middleware\__init__.py` - Helper functions
- `models\schemas.py` - Helper functions
- `models\__init__.py` - Helper functions
- `scripts\identity_card_generator.py` - Helper functions
- `scripts\reorganize_backend.py` - Helper functions
- `scripts\__init__.py` - Helper functions
- `services\agents\lifecycle.py` - Helper functions
- `services\agents\manager.py` - Helper functions
- `services\agents\memory.py` - Helper functions
- `services\agents\metrics.py` - Helper functions
- `services\agents\models.py` - Helper functions
- `services\agents\registry.py` - Helper functions
- `services\agents\storage.py` - Helper functions
- `services\agents\tools.py` - Helper functions
- `services\agents\__init__.py` - Helper functions
- `services\chat\orchestrator.py` - Helper functions
- `services\code\docker.py` - Helper functions
- `services\code\executor.py` - Helper functions
- `services\code\__init__.py` - Helper functions
- `services\llm\langchain_agent.py` - Helper functions
- `services\llm\llm_caller.py` - Helper functions
- `services\llm\prompt_builder.py` - Helper functions
- `services\llm\service.py` - Helper functions
- `services\llm\__init__.py` - Helper functions
- `services\memory\long_term.py` - Helper functions
- `services\memory\manager.py` - Helper functions
- `services\memory\short_term.py` - Helper functions
- `services\memory\__init__.py` - Helper functions
- `services\plugins\base.py` - Helper functions
- `services\plugins\registry.py` - Helper functions
- `services\plugins\search\engines\duckduckgo.py` - Helper functions
- `services\plugins\search\engines\__init__.py` - Helper functions
- `services\plugins\search\plugin.py` - Helper functions
- `services\plugins\search\__init__.py` - Helper functions
- `services\plugins\__init__.py` - Helper functions
- `services\rag\engine.py` - Helper functions
- `services\rag\__init__.py` - Helper functions
- `services\tools\executor.py` - Helper functions
- `services\tts\manager.py` - Helper functions
- `services\tts\__init__.py` - Helper functions
- `services\__init__.py` - Helper functions
- `startup_banner.py` - Helper functions
- `upgrade_script.py` - Helper functions
- `utils\async_ollama.py` - Helper functions
- `utils\__init__.py` - Helper functions
- `__init__.py` - Helper functions

**Configuration:**
- `config.py` - Settings and configuration
- `middleware\logging_config.py` - Settings and configuration

**Data Flow:**
```
CLI Input → cli.py
    ↓
core.py (orchestration)
    ↓
Analyzer (Python/JS) → Extract skeleton
    ↓
Aggregated results → Dict
    ↓
Formatter (Markdown/JSON)
    ↓
Output file
```

## 📦 External Dependencies

**External packages used:**
- `api`
- `api.chat_context`
- `api.chat_file_processor`
- `api.chat_models`
- `api.chat_rag_saver`
- `api.plugins`
- `app_factory`
- `app_lifespan`
- `app_middleware`
- `app_routes`
- `base`
- `caller`
- `chat_handlers`
- `chat_models`
- `chromadb`
- `chromadb.config`
- `client`
- `config`
- `docker`
- `duckduckgo_search`
- `engine`
- `engines.brave`
- `engines.duckduckgo`
- `engines.google`
- `engines.serper`
- `executor`
- `fastapi`
- `fastapi.exceptions`
- `fastapi.middleware.cors`
- `fastapi.responses`
- `httpx`
- `lifecycle`
- `long_term`
- `manager`
- `memory`
- `metrics`
- `middleware.error_handler`
- `models`
- `ollama`
- `prompt_builder`
- `pydantic`
- `registry`
- `requests`
- `response_parser`
- `rich`
- `rich.console`
- `rich.panel`
- `rich.table`
- `rich.text`
- `search.plugin`
- `service`
- `services.agents`
- `services.agents.lifecycle`
- `services.agents.manager`
- `services.agents.memory`
- `services.agents.metrics`
- `services.agents.models`
- `services.agents.registry`
- `services.agents.storage`
- `services.chat.orchestrator`
- `services.code`
- `services.code.docker`
- `services.llm.client`
- `services.llm.llm_caller`
- `services.llm.prompt_builder`
- `services.llm.response_parser`
- `services.memory`
- `services.plugins`
- `services.rag`
- `services.tools.executor`
- `services.tts`
- `short_term`
- `shutil`
- `starlette.exceptions`
- `startup_banner`
- `storage`
- `structlog`
- `tools`
- `traceback`
- `utils.async_ollama`
- `uvicorn`
- `yaml`

## 📊 Statistics

Files: 71 analyzed / 84 total | Original: 9,921 lines | Skeleton: 2,023 lines | Compression: 79.6%

## 📁 File Structure

├── api/
│   ├── __init__.py
│   ├── agents.py
│   ├── chat.py
│   ├── chat_context.py
│   ├── chat_file_processor.py
│   ├── chat_handlers.py
│   ├── chat_models.py
│   ├── chat_rag_saver.py
│   ├── code.py
│   ├── memory.py
│   ├── packages.py
│   ├── plugins.py
│   ├── rag.py
│   ├── system.py
│   └── tts.py
├── data/
│   ├── chroma_db/
│   │   ├── 0290f83f-7055-4822-920f-048bc9215f5a/
│   │   │   ├── data_level0.bin
│   │   │   ├── header.bin
│   │   │   ├── length.bin
│   │   │   └── link_lists.bin
│   │   └── chroma.sqlite3
│   ├── piper_models/
│   │   ├── en_US-lessac-medium.onnx
│   │   └── en_US-lessac-medium.onnx.json
│   ├── agents.json
│   └── personal_info.json
├── middleware/
│   ├── __init__.py
│   ├── error_handler.py
│   └── logging_config.py
├── models/
│   ├── __init__.py
│   └── schemas.py
├── scripts/
│   ├── __init__.py
│   ├── identity_card_generator.py
│   └── reorganize_backend.py
├── services/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── lifecycle.py
│   │   ├── manager.py
│   │   ├── memory.py
│   │   ├── metrics.py
│   │   ├── models.py
│   │   ├── registry.py
│   │   ├── storage.py
│   │   └── tools.py
│   ├── chat/
│   │   └── orchestrator.py
│   ├── code/
│   │   ├── __init__.py
│   │   ├── docker.py
│   │   └── executor.py
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── client.py
│   │   ├── langchain_agent.py
│   │   ├── llm_caller.py
│   │   ├── prompt_builder.py
│   │   ├── response_parser.py
│   │   └── service.py
│   ├── memory/
│   │   ├── __init__.py
│   │   ├── long_term.py
│   │   ├── manager.py
│   │   └── short_term.py
│   ├── plugins/
│   │   ├── search/
│   │   │   ├── engines/
│   │   │   │   ├── __init__.py
│   │   │   │   └── duckduckgo.py
│   │   │   ├── __init__.py
│   │   │   └── plugin.py
│   │   ├── __init__.py
│   │   ├── base.py
│   │   └── registry.py
│   ├── rag/
│   │   ├── __init__.py
│   │   └── engine.py
│   ├── tools/
│   │   └── executor.py
│   ├── tts/
│   │   ├── __init__.py
│   │   └── manager.py
│   └── __init__.py
├── utils/
│   ├── __init__.py
│   └── async_ollama.py
├── Dockerfile
├── __init__.py
├── app_factory.py
├── app_lifespan.py
├── app_middleware.py
├── app_routes.py
├── config.json
├── config.py
├── main.py
├── main_compressed.py
├── requirements.txt
├── startup_banner.py
└── upgrade_script.py

## api\agents.py
**Purpose:** API endpoints
**External deps:** config, fastapi, pydantic, services.agents.manager

```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from services.agents.manager import AgentType, AgentStatus

router = APIRouter()

class CreateAgentRequest(BaseModel):
    agent_type: str
    model: str = 'llama3.1:latest'
    system_prompt: Optional[str] = None
    tools: Optional[List[str]] = None
class UpdateAgentStatusRequest(BaseModel):
    status: str
    current_task: Optional[str] = None
class AddMemoryRequest(BaseModel):
    role: str
    content: str
    metadata: Optional[dict] = None
class UpdateMetricsRequest(BaseModel):
    task_completed: bool = False
    tokens_used: int = 0
    response_time: float = 0.0

@router.get('/api/agents')
async def list_agents():
    """Get all agents summary"""
    ...
@router.get('/api/agents/{agent_id}')
async def get_agent(agent_id: str):
    """Get specific agent details"""
    # Recursive
    ...
@router.post('/api/agents/create')
async def create_agent(request: CreateAgentRequest):
    """Create a new agent"""
    # Recursive
    ...
@router.delete('/api/agents/{agent_id}')
async def delete_agent(agent_id: str):
    """Delete an agent"""
    # Recursive
    ...
@router.put('/api/agents/{agent_id}/status')
async def update_agent_status(agent_id: str, request: UpdateAgentStatusRequest):
    """Update agent status"""
    # Recursive
    ...
@router.post('/api/agents/{agent_id}/memory')
async def add_to_memory(agent_id: str, request: AddMemoryRequest):
    """Add message to agent's memory"""
    ...
@router.get('/api/agents/{agent_id}/memory')
async def get_agent_memory(agent_id: str, last_n: int = 10):
    """Get agent's recent memory"""
    # Recursive
    ...
@router.delete('/api/agents/{agent_id}/memory')
async def clear_agent_memory(agent_id: str):
    """Clear agent's memory"""
    # Recursive
    ...
@router.put('/api/agents/{agent_id}/metrics')
async def update_metrics(agent_id: str, request: UpdateMetricsRequest):
    """Update agent metrics"""
    ...
@router.get('/api/agents/type/{agent_type}')
async def get_agents_by_type(agent_type: str):
    """Get all agents of a specific type"""
    # Recursive
    ...
@router.get('/api/agents/status/working')
async def get_working_agents():
    """Get all agents currently working"""
    # Recursive
    ...
@router.get('/api/agents/status/available')
async def get_available_agents():
    """Get all available (idle/waiting) agents"""
    # Recursive
    ...
@router.get('/api/agents/jarvis')
async def get_jarvis():
    """Get JARVIS agent"""
    # Recursive
    ...
```

## api\chat.py
**Purpose:** API endpoints
**External deps:** chat_handlers, chat_models, fastapi, services.chat.orchestrator, structlog

```python
from fastapi import APIRouter, HTTPException
import structlog
import time
from .chat_handlers import process_memory_command
from .chat_models import ChatRequest, ChatResponse
from services.chat.orchestrator import ChatOrchestrator

logger = structlog.get_logger()
router = APIRouter()
orchestrator = ChatOrchestrator()

@router.post('/api/chat', response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Main chat endpoint - pure routing, zero business logic"""
    # Complex (47 lines)
    ...
@router.get('/api/test-tool')
async def test_tool():
    """Test tool execution system"""
    ...
```

## api\chat_context.py
**External deps:** api.chat_file_processor, config, structlog

```python
import asyncio
import structlog
from typing import Optional
from config import config, memory, rag, conversations

logger = structlog.get_logger()

def get_base_system_prompt(prompt_style: str = 'default') -> str:
    """Get base system prompt for given style."""
    ...
def get_llm_tool_instructions() -> str:
    """Get instructions for LLM function calling (search, etc.)"""
    # Complex (47 lines)
    ...
def get_tool_execution_prompt() -> str:
    """Get prompt instructions for code execution mode."""
    # Complex (41 lines)
    ...
def get_personal_context() -> str:
    """Get personal information context from memory."""
    ...
async def get_rag_context(query: str, conversation_id: str, use_rag: bool = True) -> tuple[str, int]:
    """Get RAG context for the query."""
    # Complex (41 lines)
    ...
def build_system_prompt(prompt_style: str = 'default', enable_tools: bool = False, has_file: bool = False, file_info: Optional[dict] = None) -> str:
    """Build complete system prompt with all contexts."""
    # Complex (40 lines)
    ...
async def build_full_context(user_message: str, conversation_id: str, prompt_style: str = 'default', enable_tools: bool = False, use_rag: bool = True, has_file: bool = False, file_info: Optional[dict] = None) -> tuple[str, str, int]:
    """Build complete context including system prompt, RAG, and history."""
    # Complex (44 lines)
    ...
def get_conversation_history(conversation_id: str) -> list:
    """Get conversation history for given ID."""
    # Recursive
    ...
```

## api\chat_file_processor.py
**External deps:** structlog

```python
import re
from typing import Optional, Dict, Tuple
import structlog

logger = structlog.get_logger()

def extract_file_content(message: str) -> Tuple[str, Optional[Dict[str, str]]]:
    """Extract uploaded file content from message."""
    # Complex (39 lines)
    ...
def _parse_file_metadata(file_block: str) -> Dict[str, str]:
    """Parse file metadata from file block string."""
    ...
def format_file_for_llm(file_info: Dict[str, str], user_message: str) -> str:
    """Format file content for LLM consumption."""
    ...
def get_file_context_prompt(file_info: Dict[str, str]) -> str:
    """Generate system prompt addition for file handling."""
    ...
```

## api\chat_handlers.py
**External deps:** config, structlog

```python
from typing import Optional
import asyncio
import structlog
from config import memory, rag

logger = structlog.get_logger()

async def handle_remember_command(info: str) -> tuple[bool, str]:
    """Handle remember# command to store personal information."""
    ...
async def handle_show_memory_command() -> tuple[bool, str]:
    """Handle show-memory# command to display stored information."""
    ...
async def handle_history_stats_command(conversation_id: str) -> tuple[bool, str]:
    """Handle history-stats# command to show RAG statistics."""
    ...
async def handle_search_history_command(query: str) -> tuple[bool, str]:
    """Handle search-history# command to search past conversations."""
    # Complex (33 lines)
    ...
async def process_memory_command(message: str, conversation_id: str) -> Optional[tuple[bool, str]]:
    """Check if message is a memory command and process it."""
    # Complex (31 lines)
    ...
```

## api\chat_models.py
**Purpose:** Data models
**External deps:** pydantic

```python
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class ChatRequest(BaseModel):
    """Chat request model"""
    message: str
    model: str = 'qwen2.5-coder:1.5b-cloud'
    prompt_style: str = 'default'
    conversation_id: str = 'default'
    use_rag: bool = True
    enable_tools: bool = True
    enable_reasoning: bool = True
    max_tool_iterations: int = 5
class ChatResponse(BaseModel):
    """Chat response model"""
    response: str
    model: str
    is_memory_command: bool = False
    rag_used: bool = False
    rag_sources: int = 0
    response_time_ms: Optional[float] = None
    tool_calls: Optional[List[Dict[str, Any]]] = None
    tool_iterations: Optional[int] = 0
    reasoning: Optional[str] = None
    has_reasoning: bool = False
```

## api\chat_rag_saver.py
**External deps:** config, structlog

```python
import structlog
from config import rag

logger = structlog.get_logger()

class RAGSaver:
    """Handles saving messages to RAG in background"""
    async def save(self, user_message: str, ai_response: str, conversation_id: str):
        """Save both user and assistant messages to RAG"""
        ...
```

## api\code.py
**Purpose:** API endpoints
**External deps:** fastapi, pydantic, services.code.docker, structlog

```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict
import structlog
from services.code.docker import docker_executor

logger = structlog.get_logger()
router = APIRouter()

class ExecuteRequest(BaseModel):
    code: str
    timeout: Optional[int] = 300
    requirements: Optional[List[str]] = None
    use_docker: Optional[bool] = True
class ExecuteProjectRequest(BaseModel):
    files: Dict[str, str]
    main_file: str
    timeout: Optional[int] = 60
    requirements: Optional[List[str]] = None
class ExecuteGUIRequest(BaseModel):
    code: str
    timeout: Optional[int] = 300
    requirements: Optional[List[str]] = None

@router.post('/api/execute-direct')
async def execute_code(request: ExecuteRequest):
    """Execute Python code in isolated Docker container"""
    # Complex (89 lines)
    #   - subprocess.run: -c {code}
    ...
@router.post('/api/execute-project')
async def execute_project(request: ExecuteProjectRequest):
    """Execute multi-file Python project"""
    # Complex (32 lines)
    ...
@router.post('/api/execute-gui')
async def execute_gui(request: ExecuteGUIRequest):
    """Execute GUI application (Pygame, Tkinter, etc.)"""
    ...
@router.get('/api/docker/status')
async def docker_status():
    """Check if Docker is available"""
    ...
@router.get('/api/docker/containers')
async def list_containers():
    """List all running code execution containers"""
    ...
@router.post('/api/docker/stop/{container_id}')
async def stop_container(container_id: str):
    """Stop a running container"""
    # Recursive
    ...
@router.post('/api/install-package')
async def install_package(request: dict):
    """Install Python package"""
    # Complex (45 lines)
    #   - subprocess.run: -m pip install {package}
    ...
@router.get('/api/list-packages')
async def list_packages():
    """List installed packages in local environment"""
    #   - subprocess.run: -m pip list
    ...
```

## api\memory.py
**Purpose:** API endpoints
**External deps:** config, fastapi

```python
from fastapi import APIRouter
from config import memory

router = APIRouter()

@router.get('/api/memory')
async def get_memory():
    """Get all stored personal information"""
    ...
@router.delete('/api/memory')
async def clear_memory():
    """Clear all personal information"""
    ...
```

## api\packages.py
**Purpose:** API endpoints
**External deps:** fastapi, pydantic

```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import subprocess
import sys

router = APIRouter()

class PackageRequest(BaseModel):
    package: str

@router.post('/api/install-package')
async def install_package(request: PackageRequest):
    """Install a Python package using pip"""
    # Complex (53 lines)
    #   - subprocess.run: -m pip install {package}
    #   - subprocess.run: -m pip show
    ...
@router.get('/api/list-packages')
async def list_packages():
    """List all installed Python packages"""
    #   - subprocess.run: -m pip list
    ...
@router.post('/api/uninstall-package')
async def uninstall_package(request: PackageRequest):
    """Uninstall a Python package using pip"""
    # Complex (37 lines)
    #   - subprocess.run: -m pip uninstall -y {package}
    ...
@router.get('/api/package-info/{package_name}')
async def get_package_info(package_name: str):
    """Get detailed information about an installed package"""
    # Complex (33 lines)
    #   - subprocess.run: -m pip show {package_name}
    ...
```

## api\plugins.py
**Purpose:** API endpoints
**External deps:** fastapi, pydantic, services.plugins, structlog

```python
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

@router.get('/api/plugins')
async def list_plugins():
    """Get list of all registered plugins"""
    ...
@router.get('/api/plugins/{plugin_name}')
async def get_plugin_info(plugin_name: str):
    """Get detailed information about a specific plugin"""
    ...
@router.post('/api/plugins/execute')
async def execute_plugin(request: PluginExecuteRequest):
    """Execute a plugin"""
    # Recursive
    ...
@router.post('/api/plugins/toggle')
async def toggle_plugin(request: PluginToggleRequest):
    """Enable or disable a plugin"""
    # Complex (33 lines)
    ...
@router.get('/api/plugins/tools/schemas')
async def get_tool_schemas():
    """Get OpenAI-style tool schemas for all tool plugins"""
    # Recursive
    ...
@router.get('/api/search')
async def search_web(q: str, num_results: int = 5, engine: Optional[str] = None):
    """Quick web search endpoint"""
    # Complex (32 lines)
    ...
```

## api\rag.py
**Purpose:** API endpoints
**External deps:** config, fastapi

```python
from fastapi import APIRouter
from config import rag

router = APIRouter()

@router.get('/api/rag/stats')
async def get_rag_stats():
    """Get RAG database statistics"""
    ...
@router.post('/api/rag/search')
async def search_rag(query: str, n_results: int = 5):
    """Search past conversations semantically"""
    ...
@router.delete('/api/rag/conversation/{conversation_id}')
async def clear_rag_conversation(conversation_id: str):
    """Clear specific conversation from RAG"""
    ...
@router.delete('/api/rag/all')
async def clear_all_rag():
    """⚠️ Clear ALL RAG history - use with caution"""
    ...
```

## api\system.py
**Purpose:** API endpoints
**External deps:** config, fastapi, ollama

```python
from fastapi import APIRouter, HTTPException
import ollama
from config import config, rag

router = APIRouter()

@router.get('/api/prompts')
async def list_prompts():
    """Return available system prompt styles"""
    ...
@router.get('/api/models')
async def list_models():
    """Return installed Ollama models"""
    ...
@router.get('/api/health')
async def health_check():
    """Check if Ollama is running and RAG is initialized"""
    ...
```

## api\tts.py
**Purpose:** API endpoints
**External deps:** config, fastapi, fastapi.responses, pydantic

```python
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from config import tts

router = APIRouter()

class TTSRequest(BaseModel):
    text: str
    voice: str = 'en_US-lessac-medium'

@router.post('/api/tts')
async def text_to_speech(request: TTSRequest):
    """Convert text to speech using Piper TTS"""
    ...
@router.get('/api/tts/voices')
async def list_voices():
    """List available TTS voices"""
    ...
```

## app_factory.py
**Purpose:** API endpoints
**External deps:** app_lifespan, app_middleware, app_routes, fastapi, fastapi.middleware.cors, middleware.error_handler

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app_lifespan import lifespan_handler
from app_middleware import setup_middleware
from app_routes import register_routes
from middleware.error_handler import setup_exception_handlers

def create_app() -> FastAPI:
    """Create and configure FastAPI application"""
    # Complex (41 lines)
    ...
```

## app_lifespan.py
**External deps:** config, fastapi, services.plugins, structlog, utils.async_ollama

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
import structlog
from config import config, agent_manager, rag
from utils.async_ollama import ollama_client
from services.plugins import plugin_registry

logger = structlog.get_logger()

@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    """Manage application lifecycle"""
    # Complex (64 lines) - Data transformation
    ...
```

## app_middleware.py
**External deps:** fastapi, structlog

```python
from fastapi import FastAPI, Request
import structlog
import time

logger = structlog.get_logger()
SKIP_PATHS = {'/health', '/docs', '/openapi.json', '/redoc'}

def setup_middleware(app: FastAPI):
    """Setup custom middleware for the app"""
    # Complex (46 lines)
    ...
```

## app_routes.py
**Purpose:** API endpoints
**External deps:** api, api.plugins, config, fastapi, fastapi.responses, structlog, utils.async_ollama

```python
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import time
import structlog
from api import chat, code, system, agents, memory, rag, tts, packages
from config import config, agent_manager, rag as rag_service
from utils.async_ollama import ollama_client
from api.plugins import router as plugins_router

logger = structlog.get_logger()

def register_routes(app: FastAPI):
    """Register all API routes"""
    # Complex (98 lines)
    ...
```

## config.py
**Purpose:** Configuration
**External deps:** services.agents, services.code, services.memory, services.rag, services.tts

```python
from pathlib import Path
import json
from services.agents import AgentManager
from services.rag import RAGEngine
from services.code import CodeExecutor
from services.tts import TTSManager
from services.memory import memory_manager

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / 'data'
CHROMA_DIR = DATA_DIR / 'chroma_db'

def load_config():
    ...

config = load_config()

class MemoryManager:
    """Compatibility wrapper for old MemoryManager interface"""
    @staticmethod
    def add_personal_info(info: str) -> str:
        # Recursive
        ...
    @staticmethod
    def clear_personal_info() -> str:
        # Recursive
        ...
    @staticmethod
    def get_personal_info_context() -> str:
        ...
    @staticmethod
    def get_memory_summary() -> dict:
        ...
    @staticmethod
    def _load():
        ...
class ConversationManager:
    """Compatibility wrapper for old ConversationManager interface"""
    @staticmethod
    def add_message(conversation_id: str, role: str, content: str):
        # Recursive
        ...
    @staticmethod
    def get_conversation_history(conversation_id: str):
        # Recursive
        ...
    @staticmethod
    def clear_conversation(conversation_id: str):
        # Recursive
        ...

memory = MemoryManager()
conversations = memory
conversation_manager = memory
personal_memory = memory
rag = RAGEngine(persist_directory=str(CHROMA_DIR), em...
code_executor = CodeExecutor()
tts = TTSManager()
agent_manager = AgentManager()
memory_entries = memory_manager.long_term.get_all()
memory_count = len(memory_entries)
```

## main.py
**Purpose:** Entry point
**External deps:** app_factory, config, startup_banner, uvicorn

```python
import uvicorn
import logging
import warnings
from app_factory import create_app
from startup_banner import print_simple_startup
from config import config, agent_manager, rag

app = create_app()
```

## middleware\error_handler.py
**External deps:** fastapi, fastapi.exceptions, fastapi.responses, starlette.exceptions, structlog, traceback

```python
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import structlog
import traceback
from typing import Union

logger = structlog.get_logger()

def setup_exception_handlers(app: FastAPI):
    """Setup global exception handlers for the FastAPI app"""
    # Complex (57 lines)
    ...
```

## middleware\logging_config.py
**Purpose:** Configuration
**External deps:** structlog

```python
import structlog
import logging
import sys
from datetime import datetime

def setup_logging():
    """Configure structlog for JSON output"""
    # Complex (36 lines)
    ...

logger = setup_logging()
```

## models\schemas.py
**External deps:** pydantic

```python
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime

class Message(BaseModel):
    """Chat message model"""
    role: str
    content: str
    timestamp: Optional[datetime] = None
class AgentConfig(BaseModel):
    """Agent configuration model"""
    agent_id: str
    name: str
    system_prompt: Optional[str] = None
    model: str = 'claude-sonnet-4-20250514'
    created_at: Optional[datetime] = None
class MemoryEntry(BaseModel):
    """Memory entry model"""
    key: str
    value: Any
    timestamp: datetime
    metadata: Optional[Dict[str, Any]] = None
class CodeExecutionRequest(BaseModel):
    """Code execution request model"""
    code: str
    language: str = 'python'
    timeout: int = 30
class CodeExecutionResult(BaseModel):
    """Code execution result model"""
    success: bool
    output: Optional[str] = None
    error: Optional[str] = None
    execution_time: Optional[float] = None
class TTSRequest(BaseModel):
    """Text-to-speech request model"""
    text: str
    voice: str = 'en_US-lessac-medium'
class RAGQuery(BaseModel):
    """RAG query model"""
    query: str
    top_k: int = 5
    threshold: Optional[float] = None
```

## scripts\identity_card_generator.py
**External deps:** yaml

```python
import ast
import os
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set
import json
import argparse

class IdentityCardGenerator:
    """Auto-generates identity cards for each file in a project"""
    def __init__(self, project_path: str):
        ...
        # Attributes:
        # self.project_path = Path(project_path).resolve()
        # self.file_graph = {}
        # self.identity_cards = {}
        # self.all_python_files = set()
    def analyze_project(self) -> Dict:
        """Main entry point - analyzes entire project"""
        # Complex (31 lines)
        ...
    def _analyze_python_file(self, file_path: Path):
        """Analyze a Python file and generate its identity card"""
        # Complex (32 lines) - Data transformation
        ...
    def _analyze_javascript_file(self, file_path: Path):
        """Analyze a JavaScript file (simpler - no full AST)"""
        # Complex (30 lines) - Data transformation
        ...
    def _infer_category(self, file_path: Path, content: str) -> str:
        """Infer file category from name and content"""
        ...
    def _infer_responsibility(self, file_path: Path, tree: ast.AST, content: str) -> str:
        """Infer primary responsibility from file name and code"""
        # Complex (44 lines) - AST visitor pattern
        ...
    def _extract_dependencies(self, tree: ast.AST, content: str, file_path: Path) -> List[str]:
        """Extract ALL imports/dependencies including internal project files"""
        # Complex (35 lines) - AST visitor pattern
        ...
    def _extract_functions(self, tree: ast.AST) -> List[str]:
        """Extract function names with signatures"""
        ...
    def _extract_classes(self, tree: ast.AST) -> List[str]:
        """Extract class names"""
        ...
    def _calculate_complexity(self, content: str, tree: ast.AST) -> str:
        """Calculate code complexity"""
        ...
    def _calculate_max_depth(self, tree: ast.AST, depth: int = 0) -> int:
        """Calculate maximum nesting depth"""
        # Recursive
        ...
    def _extract_known_issues(self, content: str) -> List[str]:
        """Extract TODO, FIXME, HACK, BUG comments"""
        ...
    def _extract_error_patterns(self, tree: ast.AST, content: str) -> List[str]:
        """Extract common error patterns from try/except blocks"""
        ...
    def _generate_tags(self, file_path: Path, tree: ast.AST, content: str) -> List[str]:
        """Generate relevant tags"""
        # Complex (41 lines)
        ...
    def _infer_responsibility_js(self, file_path: Path, content: str) -> str:
        """Infer JS file responsibility"""
        ...
    def _extract_dependencies_js(self, content: str) -> List[str]:
        """Extract JS imports"""
        ...
    def _extract_functions_js(self, content: str) -> List[str]:
        """Extract JS function names"""
        ...
    def _calculate_complexity_js(self, content: str) -> str:
        """Calculate JS complexity"""
        ...
    def _extract_error_patterns_js(self, content: str) -> List[str]:
        """Extract JS error patterns"""
        ...
    def _generate_tags_js(self, file_path: Path, content: str) -> List[str]:
        """Generate JS tags"""
        ...
    def _build_reverse_dependencies(self):
        """Build 'used_by' relationships"""
        ...
    def _calculate_criticality(self):
        """Calculate which files are critical based on usage"""
        ...
    def export_yaml(self, output_path: str):
        """Export identity cards as YAML"""
        # Recursive
        ...
    def export_json(self, output_path: str):
        """Export identity cards as JSON"""
        ...
    def print_summary(self):
        """Print analysis summary"""
        ...

def main():
    ...
```

## scripts\reorganize_backend.py

```python
import os
import re
from pathlib import Path

IMPORT_MAPPINGS = {'from api_agents import': 'from api.agents imp...

def fix_imports_in_file(file_path):
    """Fix imports in a single file"""
    # Complex (36 lines)
    ...
def fix_imports_in_directory(directory):
    """Fix imports in all Python files in a directory"""
    ...
def main():
    """Main function"""
    # Complex (59 lines)
    ...
```

## services\agents\lifecycle.py
**External deps:** services.agents.models, services.agents.registry, services.agents.storage, structlog

```python
from datetime import datetime
from typing import Optional
import structlog
from services.agents.models import AgentStatus
from services.agents.registry import agent_registry
from services.agents.storage import agent_storage

logger = structlog.get_logger()

class AgentLifecycle:
    """Manages agent state transitions and lifecycle events."""
    def update_status(self, agent_id: str, status: AgentStatus, current_task: Optional[str] = None) -> bool:
        """Update agent status."""
        # Complex (45 lines)
        ...
    def assign_task(self, agent_id: str, task_description: str) -> bool:
        """Assign a task to an agent and set status to WORKING."""
        # Complex (31 lines)
        ...
    def complete_task(self, agent_id: str, success: bool = True) -> bool:
        """Mark agent's current task as completed."""
        ...
    def pause_agent(self, agent_id: str) -> bool:
        """Pause an agent's current work."""
        ...
    def resume_agent(self, agent_id: str) -> bool:
        """Resume a paused agent."""
        ...
    def reset_agent(self, agent_id: str) -> bool:
        """Reset agent to idle state, clearing current task."""
        ...

agent_lifecycle = AgentLifecycle()
```

## services\agents\manager.py
**Purpose:** Resource management
**External deps:** services.agents.lifecycle, services.agents.memory, services.agents.metrics, services.agents.models, services.agents.registry, structlog

```python
from typing import Dict, List, Optional
import structlog
from services.agents.models import Agent, AgentType, AgentStatus
from services.agents.registry import agent_registry
from services.agents.lifecycle import agent_lifecycle
from services.agents.memory import agent_memory
from services.agents.metrics import agent_metrics

logger = structlog.get_logger()

class AgentManager:
    """High-level agent management orchestrator."""
    def create_agent(self, agent_type: AgentType, model: str = 'llama3.1:latest', system_prompt: Optional[str] = None, tools: Optional[List[str]] = None) -> Agent:
        """Create a new agent"""
        # Recursive
        ...
    def get_agent(self, agent_id: str) -> Optional[Agent]:
        """Get agent by ID"""
        # Recursive
        ...
    def delete_agent(self, agent_id: str) -> bool:
        """Delete an agent (cannot delete JARVIS)"""
        # Recursive
        ...
    def get_all_agents_summary(self) -> Dict:
        """Get summary of all agents"""
        ...
    def get_agents_by_type(self, agent_type: AgentType) -> List[Agent]:
        """Get all agents of a specific type"""
        # Recursive
        ...
    def get_jarvis(self) -> Optional[Agent]:
        """Get the JARVIS agent"""
        # Recursive
        ...
    def get_available_agents(self) -> List[Agent]:
        """Get all idle/waiting agents"""
        # Recursive
        ...
    def get_working_agents(self) -> List[Agent]:
        """Get all working agents"""
        # Recursive
        ...
    def get_agent_with_least_load(self, agent_type: AgentType) -> Optional[Agent]:
        """Get agent of type with least load"""
        # Recursive
        ...
    def assign_tools_to_agent(self, agent_id: str, tools: List[str]):
        """Assign tools to an agent"""
        # Recursive
        ...
    def update_agent_status(self, agent_id: str, status: AgentStatus, current_task: Optional[str] = None):
        """Update agent status"""
        ...
    def assign_task(self, agent_id: str, task_description: str) -> bool:
        """Assign task to agent"""
        # Recursive
        ...
    def complete_task(self, agent_id: str, success: bool = True) -> bool:
        """Mark task as completed"""
        # Recursive
        ...
    def add_to_agent_memory(self, agent_id: str, role: str, content: str, metadata: Optional[Dict] = None):
        """Add message to agent's memory"""
        ...
    def get_agent_memory(self, agent_id: str, last_n: int = 10) -> List[Dict]:
        """Get agent's recent memory"""
        ...
    def clear_agent_memory(self, agent_id: str):
        """Clear agent's memory"""
        ...
    def update_agent_metrics(self, agent_id: str, task_completed: bool = False, tokens_used: int = 0, response_time: float = 0.0):
        """Update agent performance metrics"""
        ...
    def get_agent_metrics(self, agent_id: str) -> Dict:
        """Get agent's current metrics"""
        ...
    def get_agent_performance_summary(self, agent_id: str) -> Dict:
        """Get comprehensive performance summary"""
        ...
    @property
    def agents(self) -> Dict[str, Agent]:
        """Get all agents dict (backward compatibility)."""
        ...

agent_manager = AgentManager()
```

## services\agents\memory.py
**External deps:** services.agents.registry, services.agents.storage, structlog

```python
from datetime import datetime
from typing import Dict, List, Optional
import structlog
from services.agents.registry import agent_registry
from services.agents.storage import agent_storage

logger = structlog.get_logger()

class AgentMemory:
    """Manages agent-specific memory storage."""
    def add_message(self, agent_id: str, role: str, content: str, metadata: Optional[Dict] = None) -> bool:
        """Add a message to agent's memory."""
        # Complex (49 lines)
        ...
    def get_messages(self, agent_id: str, last_n: Optional[int] = None) -> List[Dict]:
        """Get agent's memory messages."""
        ...
    def get_conversation_context(self, agent_id: str, max_messages: int = 10) -> List[Dict[str, str]]:
        """Get conversation context formatted for LLM."""
        ...
    def clear_memory(self, agent_id: str) -> bool:
        """Clear all memory for an agent."""
        ...
    def get_memory_size(self, agent_id: str) -> int:
        """Get size of agent's memory."""
        ...
    def search_memory(self, agent_id: str, query: str, max_results: int = 5) -> List[Dict]:
        """Simple keyword search in agent memory."""
        ...

agent_memory = AgentMemory()
```

## services\agents\metrics.py
**External deps:** services.agents.registry, services.agents.storage, structlog

```python
import structlog
from services.agents.registry import agent_registry
from services.agents.storage import agent_storage

logger = structlog.get_logger()

class AgentMetrics:
    """Manages agent performance metrics and statistics."""
    def record_task_completion(self, agent_id: str, success: bool = True, tokens_used: int = 0, response_time: float = 0.0) -> bool:
        """Record task completion and update metrics."""
        # Complex (48 lines)
        ...
    def _update_average_response_time(self, agent, new_time: float):
        """Update running average of response time."""
        ...
    def get_metrics(self, agent_id: str) -> dict:
        """Get agent's current metrics."""
        ...
    def reset_metrics(self, agent_id: str) -> bool:
        """Reset agent's metrics to zero."""
        ...
    def get_success_rate(self, agent_id: str) -> float:
        """Calculate agent's task success rate."""
        ...
    def get_total_tasks(self, agent_id: str) -> int:
        """Get total number of tasks (completed + failed)."""
        ...
    def get_performance_summary(self, agent_id: str) -> dict:
        """Get comprehensive performance summary."""
        ...

agent_metrics = AgentMetrics()
```

## services\agents\models.py
**Purpose:** Data models

```python
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
import uuid

class AgentStatus(Enum):  # enum
    """Agent status states"""
    IDLE = 'idle'
    WORKING = 'working'
    WAITING = 'waiting'
    COMPLETED = 'completed'
    FAILED = 'failed'
    PAUSED = 'paused'
class AgentType(Enum):  # enum
    """Types of agents available"""
    JARVIS = 'jarvis'
    PLANNER = 'planner'
    BUILDER = 'builder'
    REVIEWER = 'reviewer'
    FIXER = 'fixer'
    TESTER = 'tester'
    RESEARCHER = 'researcher'
    DOCUMENTER = 'documenter'

class Agent:
    """Represents a single agent"""
    def __init__(self, agent_type: AgentType, agent_id: Optional[str] = None, model: str = 'llama3.1:latest', system_prompt: Optional[str] = None):
        ...
        # Attributes:
        # self.agent_id = agent_id or str(uuid.uuid4())
        # self.agent_type = agent_type
        # self.model = model
        # self.status = AgentStatus.IDLE
        # self.current_task = None
        # self.created_at = datetime.now().isoformat()
        # self.last_activity = datetime.now().isoformat()
        # self.system_prompt = system_prompt or self._get_default_pr...
        # self.memory: List[Dict] = []
        # self.tools: List[str] = []
        # self.metrics = {'tasks_completed': 0, 'tasks_failed'...
    def _get_default_prompt(self) -> str:
        """Get default system prompt based on agent type"""
        ...
    def to_dict(self) -> Dict:
        """Convert agent to dictionary"""
        ...
    @classmethod
    def from_dict(cls, data: Dict) -> 'Agent':
        """Create agent from dictionary"""
        ...
```

## services\agents\registry.py
**External deps:** services.agents.models, services.agents.storage, structlog

```python
from typing import Dict, List, Optional
import structlog
from services.agents.models import Agent, AgentType, AgentStatus
from services.agents.storage import agent_storage

logger = structlog.get_logger()

class AgentRegistry:
    """Central registry for agent CRUD operations."""
    def __init__(self):
        ...
        # Attributes:
        # self.agents: Dict[str, Agent] = {}
    def _load_from_storage(self):
        """Load agents from persistent storage"""
        ...
    def _save_to_storage(self):
        """Save agents to persistent storage"""
        ...
    def _ensure_jarvis_exists(self):
        """Initialize default JARVIS agent if not exists"""
        ...
    def create_agent(self, agent_type: AgentType, model: str = 'llama3.1:latest', system_prompt: Optional[str] = None, tools: Optional[List[str]] = None) -> Agent:
        """Create a new agent."""
        # Complex (38 lines)
        ...
    def get_agent(self, agent_id: str) -> Optional[Agent]:
        """Get agent by ID."""
        ...
    def get_agents_by_type(self, agent_type: AgentType) -> List[Agent]:
        """Get all agents of a specific type."""
        ...
    def get_agents_by_status(self, status: AgentStatus) -> List[Agent]:
        """Get all agents with a specific status."""
        ...
    def get_jarvis(self) -> Optional[Agent]:
        """Get the JARVIS agent"""
        ...
    def get_available_agents(self) -> List[Agent]:
        """Get all agents that are idle or waiting"""
        ...
    def get_working_agents(self) -> List[Agent]:
        """Get all agents currently working"""
        ...
    def delete_agent(self, agent_id: str) -> bool:
        """Delete an agent."""
        ...
    def get_all_agents(self) -> List[Agent]:
        """Get all agents"""
        ...
    def get_agent_count(self) -> int:
        """Get total number of agents"""
        ...
    def get_agent_with_least_load(self, agent_type: AgentType) -> Optional[Agent]:
        """Get the agent of a specific type with the least current load."""
        ...
    def assign_tools_to_agent(self, agent_id: str, tools: List[str]):
        """Assign tools to an agent."""
        ...

agent_registry = AgentRegistry()
```

## services\agents\storage.py
**Purpose:** Database operations
**External deps:** services.agents.models, structlog

```python
import json
import os
from datetime import datetime
from typing import Dict, List
import structlog
from services.agents.models import Agent

logger = structlog.get_logger()

class AgentStorage:
    """Manages agent persistence to disk."""
    def __init__(self, agents_file: str = 'data/agents.json'):
        ...
        # Attributes:
        # self.agents_file = agents_file
    def _ensure_directory(self):
        """Create data directory if it doesn't exist"""
        ...
    def load_agents(self) -> Dict[str, Agent]:
        """Load agents from file."""
        # Complex (41 lines)
        ...
    def save_agents(self, agents: Dict[str, Agent]):
        """Save agents to file."""
        ...
    def backup_agents(self):
        """Create backup of current agents file"""
        ...

agent_storage = AgentStorage()
```

## services\agents\tools.py
**External deps:** services.code.docker, structlog

```python
import structlog
from typing import Dict, Any, List, Optional
from services.code.docker import docker_executor
import json
import re

logger = structlog.get_logger()

class AgentTools:
    """Collection of tools that agents can use"""
    def __init__(self):
        ...
        # Attributes:
        # self.tools = {'execute_python_code': self.execute_...
    def get_available_tools(self) -> List[str]:
        """Get list of available tool names"""
        ...
    def get_tool_descriptions(self) -> Dict[str, str]:
        """Get descriptions of all available tools"""
        ...
    def call_tool(self, tool_name: str, **kwargs) -> Dict[str, Any]:
        """Call a tool by name with arguments"""
        ...
    def execute_python_code(self, code: str, timeout: int = 300, requirements: Optional[List[str]] = None) -> Dict[str, Any]:
        """Execute Python code in Docker container"""
        # Complex (44 lines)
        ...
    def execute_python_with_retry(self, code: str, max_retries: int = 3, timeout: int = 300, requirements: Optional[List[str]] = None, error_callback: Optional[callable] = None) -> Dict[str, Any]:
        """Execute Python code with automatic retry on failure"""
        # Complex (68 lines)
        ...
    def validate_python_syntax(self, code: str) -> Dict[str, Any]:
        """Validate Python code syntax without executing"""
        ...
    def extract_code_from_text(self, text: str) -> Dict[str, Any]:
        """Extract Python code blocks from text/markdown"""
        ...

def get_ollama_tool_definitions() -> List[Dict]:
    """Get tool definitions in Ollama function calling format"""
    # Complex (51 lines)
    ...
def process_tool_call(tool_name: str, tool_arguments: Dict) -> Dict[str, Any]:
    """Process a tool call from the LLM"""
    ...

agent_tools = AgentTools()
```

## services\agents\__init__.py
**External deps:** lifecycle, manager, memory, metrics, models, registry, storage, tools

```python
__all__ = ['AgentManager', 'agent_tools']
```

## services\chat\orchestrator.py
**External deps:** api.chat_context, api.chat_file_processor, api.chat_models, api.chat_rag_saver, config, services.llm.llm_caller, services.memory, services.plugins, services.tools.executor, structlog

```python
import structlog
import asyncio
import time
from typing import Optional
from config import config
from api.chat_models import ChatRequest, ChatResponse
from api.chat_context import build_full_context
from api.chat_file_processor import extract_file_content, format_file_for_llm
from api.chat_rag_saver import RAGSaver
from services.memory import memory_manager
from services.llm.llm_caller import LLMCaller
from services.tools.executor import ToolExecutor
from services.plugins import plugin_registry

logger = structlog.get_logger()

class ChatOrchestrator:
    """Clean orchestration of chat flow with LLM function calling"""
    def __init__(self):
        """Initialize orchestrator with service dependencies"""
        ...
        # Attributes:
        # self.llm_caller = LLMCaller()
        # self.tool_executor = ToolExecutor()
        # self.rag_saver = RAGSaver()
    async def process_chat(self, request: ChatRequest, start_time: float) -> ChatResponse:
        """Main chat processing pipeline with LLM function calling"""
        # Complex (159 lines) - Data transformation
        ...
    async def _execute_llm_tool_call(self, tool_call: dict) -> dict:
        """Execute a tool call requested by LLM"""
        # Complex (60 lines)
        ...
    def _map_tool_to_plugin(self, tool_name: str) -> Optional[str]:
        """Map LLM tool name to plugin name"""
        ...
    def _format_search_results(self, results: list) -> str:
        """Format search results for LLM context"""
        ...
    async def test_tools(self) -> dict:
        """Test tool execution system"""
        ...
```

## services\code\docker.py
**External deps:** docker, structlog

```python
import docker
import tempfile
import os
from pathlib import Path
import structlog
from typing import Dict, Optional, List
import time

logger = structlog.get_logger()

class DockerExecutor:
    def __init__(self):
        """Initialize Docker client"""
        ...
        # Attributes:
        # self.client = docker.from_env()
        # self.client = None
    def is_available(self) -> bool:
        """Check if Docker is available"""
        ...
    def get_execution_image(self) -> str:
        """Get the best available image for execution"""
        ...
    def _get_preinstalled_packages(self) -> set:
        """List of packages in our custom image"""
        ...
    def execute_python(self, code: str, timeout: int = 300, requirements: Optional[List[str]] = None, max_memory: str = '512m', cpu_quota: int = 50000) -> Dict:
        """Execute Python code in isolated Docker container with smart package handling"""
        # Complex (183 lines) - Data transformation
        ...
    def execute_gui_app(self, code: str, timeout: int = 60, requirements: Optional[List[str]] = None) -> Dict:
        """Execute GUI applications - Simplified version"""
        ...
    def execute_multi_file_project(self, files: Dict[str, str], main_file: str, timeout: int = 60, requirements: Optional[List[str]] = None) -> Dict:
        """Execute multi-file Python projects with smart package handling"""
        # Complex (135 lines) - Data transformation
        ...
    def list_running_containers(self) -> List[Dict]:
        """List all running Python execution containers"""
        ...
    def stop_container(self, container_id: str) -> bool:
        """Stop and remove a specific container"""
        ...
    def build_custom_image(self, dockerfile_path: str = None) -> Dict:
        """Build the custom Docker image with pre-installed packages"""
        # Complex (72 lines)
        ...

docker_executor = DockerExecutor()
```

## services\code\executor.py
**External deps:** shutil, structlog, traceback

```python
import subprocess
import tempfile
import os
import sys
import time
import traceback
import shutil
import asyncio
from typing import Dict, Any
import re
import structlog

logger = structlog.get_logger()

class CodeExecutor:
    def __init__(self, python_executable: str = None):
        """Initialize Code Executor"""
        ...
        # Attributes:
        # self.python_executable = python_executable or sys.executable
    async def execute_safe_async(self, code: str, timeout: int = 5) -> Dict[str, Any]:
        """Execute code in a separate Python subprocess asynchronously (non-blocking)"""
        # Complex (138 lines)
        ...
    async def self_healing_execution_async(self, prompt: str, max_attempts: int = 3):
        """ASYNC version - Extract code from prompt and execute with retries"""
        # Complex (203 lines) - Data transformation
        ...
    def execute_safe(self, code: str, timeout: int = 5) -> Dict[str, Any]:
        """SYNCHRONOUS version - Execute code in subprocess (BLOCKING)"""
        # Complex (89 lines)
        ...
    def self_healing_execution(self, prompt: str, max_attempts: int = 3):
        """SYNCHRONOUS version - Extract and execute code with retries (BLOCKING)"""
        # Complex (148 lines) - Data transformation
        ...
```

## services\code\__init__.py
**External deps:** docker, executor

```python
__all__ = ['CodeExecutor']
```

## services\llm\client.py
**External deps:** structlog, utils.async_ollama

```python
import asyncio
from typing import Dict, Any, List, Optional
import structlog
from utils.async_ollama import ollama_client

logger = structlog.get_logger()

class LLMClient:
    """Low-level client for Ollama API communication."""
    def __init__(self, model: Optional[str] = None, temperature: float = DEFAULT_TEMPERATURE, timeout: int = DEFAULT_TIMEOUT):
        """Initialize the LLM client."""
        ...
        # Attributes:
        # self.model = model or self.DEFAULT_MODEL
        # self.temperature = temperature
        # self.timeout = timeout
    async def chat(self, messages: List[Dict[str, str]], model: Optional[str] = None, temperature: Optional[float] = None, timeout: Optional[int] = None) -> Dict[str, Any]:
        """Send chat request to Ollama."""
        # Complex (81 lines) - Recursive
        # Recursive
        ...
    async def chat_stream(self, messages: List[Dict[str, str]], model: Optional[str] = None, temperature: Optional[float] = None):
        """Stream chat response from Ollama."""
        # Complex (55 lines) - Recursive
        # Recursive
        ...
    def get_model(self) -> str:
        """Get current default model."""
        ...
    def set_model(self, model: str):
        """Set default model."""
        ...

llm_client = LLMClient()
```

## services\llm\llm_caller.py
**External deps:** fastapi, structlog, utils.async_ollama

```python
import structlog
import asyncio
import json
from typing import Optional, Tuple, List, Dict, Any
from fastapi import HTTPException
from utils.async_ollama import ollama_client

logger = structlog.get_logger()

class LLMCaller:
    """Clean LLM abstraction layer with tool support"""
    def __init__(self, max_retries: int = 2, timeout: float = 60.0, retry_delay: float = 2.0, max_tool_iterations: int = 5):
        """Initialize LLM caller"""
        ...
        # Attributes:
        # self.max_retries = max_retries
        # self.timeout = timeout
        # self.retry_delay = retry_delay
        # self.max_tool_iterations = max_tool_iterations
    async def call(self, user_message: str, system_prompt: str, history: List[Dict], model: str, enable_reasoning: bool = False, tools: Optional[List[Dict[str, Any]]] = None) -> Tuple[str, Optional[str], bool, List[Dict[str, Any]]]:
        """Call LLM with automatic fallback logic and tool support"""
        # Complex (47 lines)
        ...
    async def _try_reasoning(self, user_message: str, history: List[Dict], system_prompt: str, model: str) -> Optional[Tuple[str, str, bool]]:
        """Attempt to use reasoning-enabled LLM"""
        # Complex (36 lines)
        ...
    async def _call_ollama(self, user_message: str, system_prompt: str, history: List[Dict], model: str) -> Tuple[str, None, bool]:
        """Call standard Ollama with retry logic (no tools)"""
        # Complex (90 lines)
        ...
    async def _call_with_tools(self, user_message: str, system_prompt: str, history: List[Dict], model: str, tools: List[Dict[str, Any]]) -> Tuple[str, None, bool, List[Dict[str, Any]]]:
        """Call LLM with tool support - implements agentic loop"""
        # Complex (121 lines)
        ...
    def _build_tool_system_message(self, tools: List[Dict[str, Any]]) -> str:
        """Build system message explaining available tools"""
        # Complex (52 lines)
        ...
    def _parse_tool_call(self, response: str) -> Optional[Dict[str, Any]]:
        """Parse tool call from LLM response"""
        # Complex (47 lines)
        ...
    def is_reasoning_available(self) -> bool:
        """Check if reasoning-enabled LLM is available"""
        ...
```

## services\llm\prompt_builder.py
**External deps:** structlog

```python
from typing import List, Dict, Optional
import structlog

logger = structlog.get_logger()

class LLMPromptBuilder:
    """Builds prompts for LLM interactions with reasoning support."""
    def build_messages(self, user_message: str, system_prompt: Optional[str] = None, conversation_history: Optional[List[Dict[str, str]]] = None, enable_reasoning: bool = True, tools_available: bool = False) -> List[Dict[str, str]]:
        """Build complete message array for LLM."""
        # Complex (54 lines)
        ...
    def _build_system_prompt(self, custom_prompt: Optional[str], enable_reasoning: bool, tools_available: bool = False) -> str:
        """Construct system prompt with optional reasoning instructions."""
        # Complex (33 lines)
        ...
    def create_reasoning_prompt(self, task_description: str, context: Optional[str] = None) -> str:
        """Create a prompt optimized for reasoning tasks."""
        ...
    def format_conversation_history(self, history: List[tuple]) -> List[Dict[str, str]]:
        """Convert tuple-based history to message format."""
        ...

prompt_builder = LLMPromptBuilder()
```

## services\llm\response_parser.py
**Purpose:** Analysis/parsing
**External deps:** structlog

```python
from typing import Tuple
import structlog

logger = structlog.get_logger()

class LLMResponseParser:
    """Parses LLM responses to extract reasoning and answers."""
    def parse(self, response: str) -> Tuple[str, str]:
        """Parse response to extract reasoning and answer."""
        ...
    def _parse_xml_tags(self, response: str) -> Tuple[str, str]:
        """Extract content from <thinking> and <answer> tags."""
        ...
    def _parse_patterns(self, response: str) -> Tuple[str, str]:
        """Parse using common reasoning patterns."""
        # Complex (36 lines)
        ...
    def validate_response(self, reasoning: str, answer: str) -> bool:
        """Validate that parsing produced meaningful output."""
        ...

response_parser = LLMResponseParser()
```

## services\llm\service.py
**External deps:** services.llm.client, services.llm.prompt_builder, services.llm.response_parser, structlog

```python
from typing import Optional, Dict, Any, List
import structlog
from services.llm.client import llm_client
from services.llm.prompt_builder import prompt_builder
from services.llm.response_parser import response_parser

logger = structlog.get_logger()

class LLMService:
    """High-level LLM service that orchestrates reasoning-capable interactions."""
    def __init__(self, model: Optional[str] = None, temperature: float = 0.7, timeout: int = 120):
        """Initialize the LLM service."""
        ...
        # Attributes:
        # self.model = model
        # self.temperature = temperature
        # self.timeout = timeout
    async def chat_with_reasoning(self, user_message: str, conversation_history: Optional[List[Dict[str, str]]] = None, system_prompt: Optional[str] = None, model: Optional[str] = None) -> Dict[str, Any]:
        """Send a message and get response with reasoning."""
        # Complex (68 lines)
        ...
    async def chat_simple(self, user_message: str, conversation_history: Optional[List[Dict[str, str]]] = None, system_prompt: Optional[str] = None, model: Optional[str] = None) -> Dict[str, Any]:
        """Simple chat without reasoning (faster for basic interactions)."""
        # Complex (47 lines)
        ...
    def _create_error_result(self, error_type: str, error_message: str, model: str) -> Dict[str, Any]:
        """Create standardized error result."""
        ...

llm_service = LLMService()
```

## services\llm\__init__.py
**External deps:** caller, client, prompt_builder, response_parser, service

```python
__all__ = ['LLMCaller', 'llm_service']
```

## services\memory\long_term.py
**Purpose:** Database operations

```python
import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class LongTermMemory:
    """Manages persistent personal information (survives restarts)"""
    def __init__(self, filepath: str = 'data/personal_info.json'):
        """Initialize long-term memory with file-based persistence"""
        ...
        # Attributes:
        # self.filepath = filepath
        # self.data: List[Dict] = []
    def _ensure_directory(self) -> None:
        """Create data directory if it doesn't exist"""
        ...
    def _load(self) -> None:
        """Load personal info from JSON file"""
        ...
    def _save(self) -> None:
        """Save personal info to JSON file"""
        ...
    def add(self, info: str) -> str:
        """Store new personal information"""
        ...
    def get_all(self) -> List[Dict]:
        """Get all stored personal information"""
        ...
    def get_by_id(self, entry_id: int) -> Optional[Dict]:
        """Get specific entry by ID"""
        ...
    def search(self, query: str) -> List[Dict]:
        """Search personal info by keyword"""
        ...
    def delete(self, entry_id: int) -> str:
        """Delete specific entry by ID"""
        ...
    def clear(self) -> str:
        """Clear all personal information"""
        ...
    def get_context_for_llm(self) -> str:
        """Format personal info for injection into system prompt"""
        ...
    def get_summary(self) -> Dict:
        """Get summary statistics about stored memories"""
        ...
```

## services\memory\manager.py
**Purpose:** Resource management
**External deps:** long_term, short_term

```python
from typing import List, Dict
from .short_term import ShortTermMemory
from .long_term import LongTermMemory

class MemoryManager:
    """Unified memory interface - combines short-term and long-term memory"""
    def __init__(self, max_conversation_messages: int = 20, personal_info_path: str = 'data/personal_info.json'):
        """Initialize memory manager with both memory types"""
        ...
        # Attributes:
        # self.short_term = ShortTermMemory(max_messages=max_conv...
        # self.long_term = LongTermMemory(filepath=personal_info...
    def add_message(self, conversation_id: str, role: str, content: str) -> None:
        """Add message to conversation history"""
        # Recursive
        ...
    def get_conversation_history(self, conversation_id: str) -> List[Dict]:
        """Get recent conversation messages for LLM context"""
        ...
    def clear_conversation(self, conversation_id: str) -> None:
        """Clear specific conversation from memory"""
        ...
    def add_personal_info(self, info: str) -> str:
        """Store persistent personal information"""
        ...
    def get_personal_info(self) -> List[Dict]:
        """Get all stored personal information"""
        ...
    def search_personal_info(self, query: str) -> List[Dict]:
        """Search personal info by keyword"""
        ...
    def clear_personal_info(self) -> str:
        """Clear all persistent personal information"""
        ...
    def build_full_context(self, conversation_id: str) -> Dict:
        """Build complete memory context for LLM"""
        ...
    def get_system_prompt_context(self, conversation_id: str) -> str:
        """Get memory context formatted for system prompt injection"""
        ...
    def get_memory_stats(self) -> Dict:
        """Get comprehensive memory statistics"""
        ...
    def clear_all_memory(self) -> Dict[str, str]:
        """Clear ALL memory (use with caution!)"""
        ...

memory_manager = MemoryManager()

def add_message(conversation_id: str, role: str, content: str):
    """Legacy function - use memory_manager.add_message() instead"""
    # Recursive
    ...
def get_conversation_history(conversation_id: str) -> List[Dict]:
    """Legacy function - use memory_manager.get_conversation_history() instead"""
    # Recursive
    ...
```

## services\memory\short_term.py

```python
from typing import List, Dict

class ShortTermMemory:
    """Manages recent conversation history (in-memory only)"""
    def __init__(self, max_messages: int = 20):
        """Initialize short-term memory"""
        ...
        # Attributes:
        # self.max_messages = max_messages
        # self.conversations: Dict[str, List[Dict]] = {}
    def add_message(self, conversation_id: str, role: str, content: str) -> None:
        """Add a message to conversation history"""
        ...
    def get_history(self, conversation_id: str) -> List[Dict]:
        """Get conversation history for LLM context"""
        ...
    def get_context_summary(self, conversation_id: str) -> str:
        """Get a human-readable summary of the conversation"""
        ...
    def clear(self, conversation_id: str) -> None:
        """Clear specific conversation from memory"""
        ...
    def clear_all(self) -> None:
        """Clear all conversations from memory"""
        ...
    def get_stats(self) -> Dict:
        """Get memory statistics"""
        ...
```

## services\memory\__init__.py
**External deps:** long_term, manager, short_term

```python
from .manager import MemoryManager, memory_manager
from .short_term import ShortTermMemory
from .long_term import LongTermMemory

__all__ = ['MemoryManager', 'memory_manager', 'ShortTermM...
```

## services\plugins\base.py
**External deps:** structlog

```python
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import structlog

logger = structlog.get_logger()

class Plugin(ABC):
    """Base class for all plugins"""
    def __init__(self):
        ...
        # Attributes:
        # self.enabled = True
        # self.logger = structlog.get_logger(name=self.name)
    @property
    @abstractmethod
    def name(self) -> str:
        """Unique plugin name (e.g., 'search', 'email')"""
        ...
    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable description of what plugin does"""
        ...
    @property
    @abstractmethod
    def version(self) -> str:
        """Plugin version (e.g., '1.0.0')"""
        ...
    @abstractmethod
    async def execute(self, query: str, **kwargs) -> Dict[str, Any]:
        """Main plugin execution"""
        ...
    async def initialize(self) -> bool:
        """Optional: Initialize plugin (load models, connect APIs, etc.)"""
        ...
    async def cleanup(self) -> bool:
        """Optional: Cleanup plugin resources"""
        ...
    def enable(self):
        """Enable this plugin"""
        ...
    def disable(self):
        """Disable this plugin"""
        ...
    def is_enabled(self) -> bool:
        """Check if plugin is enabled"""
        ...
    def get_info(self) -> Dict[str, Any]:
        """Get plugin metadata"""
        ...
    def get_config_schema(self) -> Optional[Dict[str, Any]]:
        """Optional: Define configuration schema for this plugin"""
        ...
    def validate_config(self, config: Dict[str, Any]) -> bool:
        """Optional: Validate plugin configuration"""
        ...
class ToolPlugin(Plugin):
    """Base class for tool plugins (search, calculator, etc.)"""
    @property
    @abstractmethod
    def tool_schema(self) -> Dict[str, Any]:
        """OpenAI-style tool schema for LLM function calling"""
        ...
    async def call_as_tool(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Call plugin as a tool (for LLM function calling)"""
        ...
class IntegrationPlugin(Plugin):
    """Base class for integration plugins (email, calendar, etc.)"""
    @property
    @abstractmethod
    def requires_auth(self) -> bool:
        """Whether this plugin requires authentication"""
        ...
    @abstractmethod
    async def authenticate(self, credentials: Dict[str, str]) -> bool:
        """Authenticate with external service"""
        ...
    @abstractmethod
    async def test_connection(self) -> bool:
        """Test connection to external service"""
        ...
```

## services\plugins\registry.py
**External deps:** base, structlog

```python
from typing import Dict, List, Optional, Any
import structlog
from .base import Plugin, ToolPlugin, IntegrationPlugin

logger = structlog.get_logger()

class PluginRegistry:
    """Central plugin management system"""
    def __init__(self):
        ...
        # Attributes:
        # self._plugins: Dict[str, Plugin] = {}
        # self._initialized = False
    async def initialize(self):
        """Initialize all registered plugins"""
        # Recursive
        ...
    def register(self, plugin: Plugin):
        """Register a new plugin"""
        ...
    def unregister(self, plugin_name: str) -> bool:
        """Unregister a plugin"""
        ...
    def get_plugin(self, plugin_name: str) -> Optional[Plugin]:
        """Get plugin by name"""
        ...
    def get_all_plugins(self) -> List[Plugin]:
        """Get list of all registered plugins"""
        ...
    def get_enabled_plugins(self) -> List[Plugin]:
        """Get list of enabled plugins"""
        ...
    def get_tool_plugins(self) -> List[ToolPlugin]:
        """Get all tool plugins (for LLM function calling)"""
        ...
    def enable_plugin(self, plugin_name: str) -> bool:
        """Enable a plugin"""
        ...
    def disable_plugin(self, plugin_name: str) -> bool:
        """Disable a plugin"""
        ...
    async def execute_plugin(self, plugin_name: str, query: str, **kwargs) -> Dict[str, Any]:
        """Execute a plugin"""
        # Complex (51 lines)
        ...
    def get_plugins_info(self) -> List[Dict[str, Any]]:
        """Get information about all plugins"""
        ...
    def get_tool_schemas(self) -> List[Dict[str, Any]]:
        """Get OpenAI-style tool schemas for all tool plugins"""
        ...
    async def cleanup(self):
        """Cleanup all plugins"""
        # Recursive
        ...

plugin_registry = PluginRegistry()
```

## services\plugins\search\engines\duckduckgo.py
**External deps:** duckduckgo_search, structlog

```python
from typing import List, Dict, Any
import structlog

logger = structlog.get_logger()

class DuckDuckGoEngine:
    """DuckDuckGo search implementation"""
    def __init__(self):
        ...
        # Attributes:
        # self.name = 'duckduckgo'
        # self._client = None
    async def initialize(self):
        """Initialize DuckDuckGo client"""
        ...
    async def search(self, query: str, num_results: int = 5, **kwargs) -> List[Dict[str, Any]]:
        """Search DuckDuckGo"""
        # Complex (55 lines)
        ...
```

## services\plugins\search\engines\__init__.py

```python
__all__ = []
```

## services\plugins\search\plugin.py
**External deps:** base, engines.brave, engines.duckduckgo, engines.google, engines.serper, structlog

```python
from typing import Dict, Any, List, Optional
import structlog
from ..base import ToolPlugin

logger = structlog.get_logger()

class SearchPlugin(ToolPlugin):
    """Web search plugin with multiple engine support"""
    def __init__(self, default_engine: str = 'duckduckgo'):
        # Recursive
        ...
        # Attributes:
        # self.default_engine = default_engine
        # self.engines = {}
    def _load_engines(self):
        """Load available search engines"""
        ...
    @property
    def name(self) -> str:
        ...
    @property
    def description(self) -> str:
        ...
    @property
    def version(self) -> str:
        ...
    @property
    def tool_schema(self) -> Dict[str, Any]:
        """OpenAI-style tool schema for LLM function calling"""
        # Complex (34 lines)
        ...
    async def execute(self, query: str, num_results: int = 5, engine: Optional[str] = None, **kwargs) -> Dict[str, Any]:
        """Execute web search"""
        # Complex (79 lines)
        ...
    def get_available_engines(self) -> List[str]:
        """Get list of available search engines"""
        ...
    def set_default_engine(self, engine: str) -> bool:
        """Set default search engine"""
        ...
    async def initialize(self) -> bool:
        """Initialize all search engines"""
        # Recursive
        ...
```

## services\plugins\__init__.py
**External deps:** base, registry, search.plugin, structlog

```python
from .base import Plugin, ToolPlugin, IntegrationPlugin
from .registry import PluginRegistry, plugin_registry

def load_plugins():
    """Load all available plugins"""
    ...

__all__ = ['Plugin', 'ToolPlugin', 'IntegrationPlugin', '...
```

## services\rag\engine.py
**External deps:** chromadb, chromadb.config, structlog, utils.async_ollama

```python
import chromadb
from chromadb.config import Settings
import asyncio
from utils.async_ollama import ollama_client
import structlog
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import json

logger = structlog.get_logger()

class RAGEngine:
    def __init__(self, persist_directory: str = 'data/chroma_db', embedding_model: str = 'nomic-embed-text:latest', collection_name: str = 'conversations'):
        ...
        # Attributes:
        # self.embedding_model = embedding_model
        # self.persist_directory = persist_directory
        # self.client = chromadb.PersistentClient(path=persis...
        # self.collection = self.client.get_or_create_collection(...
    async def _get_embedding(self, text: str) -> List[float]:
        """Generate embeddings asynchronously"""
        ...
    async def save_message(self, role: str, content: str, conversation_id: str = 'default', metadata: Optional[Dict] = None):
        """Save message asynchronously"""
        # Complex (37 lines)
        ...
    async def search_similar(self, query: str, n_results: int = 5, conversation_id: Optional[str] = None, days_back: Optional[int] = None) -> List[Dict]:
        """Search similar messages asynchronously"""
        # Complex (41 lines)
        ...
    async def get_smart_context(self, current_query: str, conversation_id: str = 'default', max_results: int = 3, relevance_threshold: float = 0.7) -> str:
        """Get smart context asynchronously with parallel queries"""
        # Complex (56 lines) - Data transformation
        ...
    def get_conversation_summary(self, conversation_id: str = 'default') -> Dict:
        """Get conversation summary (synchronous - no embedding needed)"""
        # Complex (31 lines) - Data transformation
        ...
    def get_all_stats(self) -> Dict:
        """Get all RAG stats (synchronous - no embedding needed)"""
        ...
    def clear_conversation(self, conversation_id: str):
        """Clear specific conversation (synchronous - no embedding needed)"""
        ...
    def clear_all(self):
        """Clear all conversations (synchronous - no embedding needed)"""
        ...
```

## services\rag\__init__.py
**External deps:** engine

```python
__all__ = ['RAGEngine']
```

## services\tools\executor.py
**External deps:** structlog

```python
import structlog
from typing import Tuple, List, Dict, Any, Optional

logger = structlog.get_logger()

class ToolExecutor:
    """Clean tool execution abstraction"""
    def __init__(self, default_timeout: int = 300):
        """Initialize tool executor"""
        ...
        # Attributes:
        # self.default_timeout = default_timeout
    async def execute_if_present(self, ai_response: str, timeout: Optional[int] = None) -> Tuple[str, List[Dict[str, Any]]]:
        """Check AI response for code blocks and execute them"""
        # Complex (40 lines)
        ...
    def _detect_code_blocks(self, text: str) -> bool:
        """Detect if text contains executable code blocks"""
        ...
    async def _extract_and_execute(self, ai_response: str, timeout: int) -> Tuple[str, Optional[Dict[str, Any]]]:
        """Extract code from response and execute it"""
        # Complex (63 lines)
        ...
    def _format_response_with_result(self, original_response: str, exec_result: Dict[str, Any]) -> str:
        """Append execution result to AI response"""
        ...
    async def test_execution(self) -> Dict[str, Any]:
        """Test tool execution system"""
        # Complex (36 lines)
        ...
    def is_available(self) -> bool:
        """Check if tool execution is available"""
        ...
```

## services\tts\manager.py
**Purpose:** Resource management
**External deps:** requests

```python
import subprocess
import tempfile
import os
import sys
from pathlib import Path
import requests
import json

class TTSManager:
    def __init__(self, voice: str = 'en_US-lessac-medium'):
        """Initialize TTS Manager"""
        ...
        # Attributes:
        # self.voice = voice
        # self.models_dir = Path('data/piper_models')
        # self.model_file = self.models_dir / f'{voice}.onnx'
        # self.config_file = self.models_dir / f'{voice}.onnx.json'
    def _check_piper_installed(self):
        """Check if Piper is installed"""
        #   - subprocess.run: piper --help
        ...
    def _ensure_model_downloaded(self):
        """Download Piper voice model if not present"""
        # Complex (55 lines)
        #   - requests.get: {model_url}
        #   - requests.get: {config_url}
        ...
    def generate_speech(self, text: str, output_path: str = None) -> str:
        """Generate speech from text"""
        # Complex (87 lines)
        ...
    def _clean_text(self, text: str) -> str:
        """Clean text for TTS (remove markdown, emojis, etc.)"""
        # Complex (40 lines)
        ...
    def cleanup_old_files(self, max_age_seconds: int = 3600):
        """Clean up old temporary audio files"""
        ...
```

## services\tts\__init__.py
**External deps:** manager

```python
__all__ = ['TTSManager']
```

## startup_banner.py
**External deps:** rich, rich.console, rich.panel, rich.table, rich.text, structlog

```python
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
import structlog

console = Console()

def print_startup_banner(config_info: dict):
    """Print a clean, beautiful startup banner"""
    # Complex (62 lines)
    ...
def print_simple_startup(config_info: dict):
    """Print a minimal, clean startup (no ASCII art)"""
    ...
def print_error(message: str):
    """Print error in clean format"""
    ...
def print_warning(message: str):
    """Print warning in clean format"""
    ...
def print_success(message: str):
    """Print success message in clean format"""
    ...
def configure_clean_logging():
    """Configure structlog to be less verbose"""
    ...
```

## upgrade_script.py

```python
import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, description):
    """Run a command and handle errors"""
    ...
def main():
    # Complex (40 lines)
    ...
```

## utils\async_ollama.py
**External deps:** httpx, structlog

```python
import httpx
from typing import List, Dict, Optional, AsyncGenerator
import structlog
import json

logger = structlog.get_logger()

class AsyncOllamaClient:
    def __init__(self, base_url: str = 'http://localhost:11434'):
        ...
        # Attributes:
        # self.base_url = base_url
        # self.timeout = httpx.Timeout(60.0, connect=10.0)
    async def chat(self, model: str, messages: List[Dict[str, str]], stream: bool = False, options: Optional[Dict] = None) -> Dict:
        """Non-blocking chat completion"""
        # Complex (65 lines)
        ...
    async def embeddings(self, model: str, prompt: str) -> Dict:
        """Non-blocking embeddings generation"""
        # Complex (36 lines)
        ...
    async def list_models(self) -> Dict:
        """Get list of available models"""
        ...
    async def health_check(self) -> bool:
        """Check if Ollama is reachable"""
        ...

ollama_client = AsyncOllamaClient()
```

## __init__.py
**External deps:** base, registry, search.plugin, structlog

```python
from .base import Plugin, ToolPlugin, IntegrationPlugin
from .registry import PluginRegistry, plugin_registry

def load_plugins():
    """Load all available plugins"""
    ...

__all__ = ['Plugin', 'ToolPlugin', 'IntegrationPlugin', '...
```