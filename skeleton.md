# Project Skeleton: jarvis-ai (Minimal View)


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
→ `backend\services\llm\response_parser.py`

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
- `backend\main.py` - Parses CLI args, routes commands
- `backend\services\llm\client.py` - Parses CLI args, routes commands

**Analyzers:**
- `backend\services\llm\response_parser.py` - Extracts code structure per language

**Utilities:**
- `backend\api\agents.py` - Helper functions
- `backend\api\chat.py` - Helper functions
- `backend\api\chat_context.py` - Helper functions
- `backend\api\chat_file_processor.py` - Helper functions
- `backend\api\chat_handlers.py` - Helper functions
- `backend\api\chat_models.py` - Helper functions
- `backend\api\chat_rag_saver.py` - Helper functions
- `backend\api\code.py` - Helper functions
- `backend\api\memory.py` - Helper functions
- `backend\api\packages.py` - Helper functions
- `backend\api\plugins.py` - Helper functions
- `backend\api\rag.py` - Helper functions
- `backend\api\system.py` - Helper functions
- `backend\api\tts.py` - Helper functions
- `backend\api\__init__.py` - Helper functions
- `backend\app_factory.py` - Helper functions
- `backend\app_lifespan.py` - Helper functions
- `backend\app_middleware.py` - Helper functions
- `backend\app_routes.py` - Helper functions
- `backend\middleware\error_handler.py` - Helper functions
- `backend\middleware\__init__.py` - Helper functions
- `backend\models\schemas.py` - Helper functions
- `backend\models\__init__.py` - Helper functions
- `backend\scripts\identity_card_generator.py` - Helper functions
- `backend\scripts\reorganize_backend.py` - Helper functions
- `backend\scripts\__init__.py` - Helper functions
- `backend\services\agents\lifecycle.py` - Helper functions
- `backend\services\agents\manager.py` - Helper functions
- `backend\services\agents\memory.py` - Helper functions
- `backend\services\agents\metrics.py` - Helper functions
- `backend\services\agents\models.py` - Helper functions
- `backend\services\agents\registry.py` - Helper functions
- `backend\services\agents\storage.py` - Helper functions
- `backend\services\agents\tools.py` - Helper functions
- `backend\services\agents\__init__.py` - Helper functions
- `backend\services\chat\orchestrator.py` - Helper functions
- `backend\services\code\docker.py` - Helper functions
- `backend\services\code\executor.py` - Helper functions
- `backend\services\code\__init__.py` - Helper functions
- `backend\services\llm\llm_caller.py` - Helper functions
- `backend\services\llm\prompt_builder.py` - Helper functions
- `backend\services\llm\service.py` - Helper functions
- `backend\services\llm\__init__.py` - Helper functions
- `backend\services\memory\long_term.py` - Helper functions
- `backend\services\memory\manager.py` - Helper functions
- `backend\services\memory\short_term.py` - Helper functions
- `backend\services\memory\__init__.py` - Helper functions
- `backend\services\plugins\base.py` - Helper functions
- `backend\services\plugins\registry.py` - Helper functions
- `backend\services\plugins\search\engines\duckduckgo.py` - Helper functions
- `backend\services\plugins\search\engines\__init__.py` - Helper functions
- `backend\services\plugins\search\plugin.py` - Helper functions
- `backend\services\plugins\search\__init__.py` - Helper functions
- `backend\services\plugins\__init__.py` - Helper functions
- `backend\services\rag\engine.py` - Helper functions
- `backend\services\rag\__init__.py` - Helper functions
- `backend\services\tools\executor.py` - Helper functions
- `backend\services\tts\manager.py` - Helper functions
- `backend\services\tts\__init__.py` - Helper functions
- `backend\services\__init__.py` - Helper functions
- `backend\startup_banner.py` - Helper functions
- `backend\upgrade_script.py` - Helper functions
- `backend\utils\async_ollama.py` - Helper functions
- `backend\utils\__init__.py` - Helper functions
- `backend\__init__.py` - Helper functions
- `frontend\src\App.js` - Helper functions
- `frontend\src\App.test.js` - Helper functions
- `frontend\src\components\Chat\ChatInput.js` - Helper functions
- `frontend\src\components\Chat\MessageItem.js` - Helper functions
- `frontend\src\components\Chat\MessageList.js` - Helper functions
- `frontend\src\components\Code\CodePanel.js` - Helper functions
- `frontend\src\components\Code\CodeTerminal.js` - Helper functions
- `frontend\src\components\Code\index.js` - Helper functions
- `frontend\src\components\Common\StatusMessages.js` - Helper functions
- `frontend\src\components\Header\Header.js` - Helper functions
- `frontend\src\components\Layout\index.js` - Helper functions
- `frontend\src\components\Layout\Sidebar.js` - Helper functions
- `frontend\src\hooks\useAppEffects.js` - Helper functions
- `frontend\src\hooks\useAppState.js` - Helper functions
- `frontend\src\hooks\useBackendHealth.js` - Helper functions
- `frontend\src\hooks\useChat.js` - Helper functions
- `frontend\src\hooks\useModels.js` - Helper functions
- `frontend\src\hooks\useVoice.js` - Helper functions
- `frontend\src\index.js` - Helper functions
- `frontend\src\reportWebVitals.js` - Helper functions
- `frontend\src\services\agentService.js` - Helper functions
- `frontend\src\services\api.js` - Helper functions
- `frontend\src\services\chatService.js` - Helper functions
- `frontend\src\services\healthService.js` - Helper functions
- `frontend\src\services\modelService.js` - Helper functions
- `frontend\src\setupTests.js` - Helper functions
- `frontend\src\utils\messageRenderer.js` - Helper functions
- `frontend\src\utils\voiceCallbacks.js` - Helper functions
- `frontend\src\utils\voiceManager.js` - Helper functions

**Configuration:**
- `backend\config.py` - Settings and configuration
- `backend\middleware\logging_config.py` - Settings and configuration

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
- `@testing-library/react`
- `api`
- `api.chat_context`
- `api.chat_file_processor`
- `api.chat_models`
- `api.chat_rag_saver`
- `app_factory`
- `app_lifespan`
- `app_middleware`
- `app_routes`
- `axios`
- `base`
- `caller`
- `chat_file_processor`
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
- `react`
- `react-dom/client`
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

Files: 99 analyzed / 131 total | Original: 12,179 lines | Skeleton: 2,262 lines | Compression: 81.4%

## 📁 File Structure

├── backend/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── agents.py
│   │   ├── chat.py
│   │   ├── chat_context.py
│   │   ├── chat_file_processor.py
│   │   ├── chat_handlers.py
│   │   ├── chat_models.py
│   │   ├── chat_rag_saver.py
│   │   ├── code.py
│   │   ├── memory.py
│   │   ├── packages.py
│   │   ├── plugins.py
│   │   ├── rag.py
│   │   ├── system.py
│   │   └── tts.py
│   ├── data/
│   │   ├── chroma_db/
│   │   │   ├── 0290f83f-7055-4822-920f-048bc9215f5a/
│   │   │   │   ├── data_level0.bin
│   │   │   │   ├── header.bin
│   │   │   │   ├── length.bin
│   │   │   │   └── link_lists.bin
│   │   │   └── chroma.sqlite3
│   │   ├── piper_models/
│   │   │   ├── en_US-lessac-medium.onnx
│   │   │   └── en_US-lessac-medium.onnx.json
│   │   ├── agents.json
│   │   └── personal_info.json
│   ├── middleware/
│   │   ├── __init__.py
│   │   ├── error_handler.py
│   │   └── logging_config.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   ├── scripts/
│   │   ├── __init__.py
│   │   ├── identity_card_generator.py
│   │   └── reorganize_backend.py
│   ├── services/
│   │   ├── agents/
│   │   │   ├── __init__.py
│   │   │   ├── lifecycle.py
│   │   │   ├── manager.py
│   │   │   ├── memory.py
│   │   │   ├── metrics.py
│   │   │   ├── models.py
│   │   │   ├── registry.py
│   │   │   ├── storage.py
│   │   │   └── tools.py
│   │   ├── chat/
│   │   │   └── orchestrator.py
│   │   ├── code/
│   │   │   ├── __init__.py
│   │   │   ├── docker.py
│   │   │   └── executor.py
│   │   ├── llm/
│   │   │   ├── __init__.py
│   │   │   ├── client.py
│   │   │   ├── llm_caller.py
│   │   │   ├── prompt_builder.py
│   │   │   ├── response_parser.py
│   │   │   └── service.py
│   │   ├── memory/
│   │   │   ├── __init__.py
│   │   │   ├── long_term.py
│   │   │   ├── manager.py
│   │   │   └── short_term.py
│   │   ├── plugins/
│   │   │   ├── search/
│   │   │   │   ├── engines/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   └── duckduckgo.py
│   │   │   │   ├── __init__.py
│   │   │   │   └── plugin.py
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   └── registry.py
│   │   ├── rag/
│   │   │   ├── __init__.py
│   │   │   └── engine.py
│   │   ├── tools/
│   │   │   └── executor.py
│   │   ├── tts/
│   │   │   ├── __init__.py
│   │   │   └── manager.py
│   │   └── __init__.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── async_ollama.py
│   ├── Dockerfile
│   ├── __init__.py
│   ├── app_factory.py
│   ├── app_lifespan.py
│   ├── app_middleware.py
│   ├── app_routes.py
│   ├── config.json
│   ├── config.py
│   ├── main.py
│   ├── main_compressed.py
│   ├── requirements.txt
│   ├── startup_banner.py
│   └── upgrade_script.py
├── frontend/
│   ├── public/
│   │   ├── favicon.ico
│   │   ├── index.html
│   │   ├── logo192.png
│   │   ├── logo512.png
│   │   ├── manifest.json
│   │   └── robots.txt
│   ├── src/
│   │   ├── components/
│   │   │   ├── Chat/
│   │   │   │   ├── ChatInput.js
│   │   │   │   ├── MessageItem.js
│   │   │   │   └── MessageList.js
│   │   │   ├── Code/
│   │   │   │   ├── CodePanel.css
│   │   │   │   ├── CodePanel.js
│   │   │   │   ├── CodeTerminal.css
│   │   │   │   ├── CodeTerminal.js
│   │   │   │   └── index.js
│   │   │   ├── Common/
│   │   │   │   └── StatusMessages.js
│   │   │   ├── Header/
│   │   │   │   └── Header.js
│   │   │   └── Layout/
│   │   │       ├── Sidebar.js
│   │   │       └── index.js
│   │   ├── hooks/
│   │   │   ├── useAppEffects.js
│   │   │   ├── useAppState.js
│   │   │   ├── useBackendHealth.js
│   │   │   ├── useChat.js
│   │   │   ├── useModels.js
│   │   │   └── useVoice.js
│   │   ├── services/
│   │   │   ├── agentService.js
│   │   │   ├── api.js
│   │   │   ├── chatService.js
│   │   │   ├── healthService.js
│   │   │   └── modelService.js
│   │   ├── styles/
│   │   │   ├── themes/
│   │   │   │   └── hacker-theme.css
│   │   │   ├── App.css
│   │   │   ├── AppLayout.css
│   │   │   ├── code-blocks.css
│   │   │   └── index.css
│   │   ├── utils/
│   │   │   ├── messageRenderer.js
│   │   │   ├── voiceCallbacks.js
│   │   │   └── voiceManager.js
│   │   ├── App.js
│   │   ├── App.test.js
│   │   ├── index.js
│   │   ├── logo.svg
│   │   ├── reportWebVitals.js
│   │   └── setupTests.js
│   ├── .gitignore
│   ├── package-lock.json
│   └── package.json
├── all.cmd
└── skeleton.md

## backend\api\agents.py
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

## backend\api\chat.py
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

## backend\api\chat_context.py
**External deps:** chat_file_processor, config, structlog

```python
import asyncio
import structlog
from typing import Optional
from config import config, memory, rag, conversations

logger = structlog.get_logger()

def get_base_system_prompt(prompt_style: str = 'default') -> str:
    """Get base system prompt for given style."""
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
    # Complex (36 lines)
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

## backend\api\chat_file_processor.py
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

## backend\api\chat_handlers.py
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

## backend\api\chat_models.py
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
    enable_tools: bool = False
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

## backend\api\chat_rag_saver.py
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

## backend\api\code.py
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

## backend\api\memory.py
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

## backend\api\packages.py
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

## backend\api\plugins.py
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

## backend\api\rag.py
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

## backend\api\system.py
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

## backend\api\tts.py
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

## backend\app_factory.py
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

## backend\app_lifespan.py
**External deps:** config, fastapi, structlog, utils.async_ollama

```python
from contextlib import asynccontextmanager
from fastapi import FastAPI
import structlog
from config import config, agent_manager, rag
from utils.async_ollama import ollama_client

logger = structlog.get_logger()

@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    """Manage application lifecycle"""
    # Complex (48 lines)
    ...
```

## backend\app_middleware.py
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

## backend\app_routes.py
**Purpose:** API endpoints
**External deps:** api, config, fastapi, fastapi.responses, structlog, utils.async_ollama

```python
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import time
import structlog
from api import chat, code, system, agents, memory, rag, tts, packages
from config import config, agent_manager, rag as rag_service
from utils.async_ollama import ollama_client

logger = structlog.get_logger()

def register_routes(app: FastAPI):
    """Register all API routes"""
    # Complex (97 lines)
    ...
```

## backend\config.py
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

## backend\main.py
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

## backend\middleware\error_handler.py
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

## backend\middleware\logging_config.py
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

## backend\models\schemas.py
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

## backend\scripts\identity_card_generator.py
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

## backend\scripts\reorganize_backend.py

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

## backend\services\agents\lifecycle.py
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

## backend\services\agents\manager.py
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

## backend\services\agents\memory.py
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

## backend\services\agents\metrics.py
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

## backend\services\agents\models.py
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

## backend\services\agents\registry.py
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

## backend\services\agents\storage.py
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

## backend\services\agents\tools.py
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

## backend\services\agents\__init__.py
**External deps:** lifecycle, manager, memory, metrics, models, registry, storage, tools

```python
__all__ = ['AgentManager', 'agent_tools']
```

## backend\services\chat\orchestrator.py
**External deps:** api.chat_context, api.chat_file_processor, api.chat_models, api.chat_rag_saver, config, services.llm.llm_caller, services.memory, services.tools.executor, structlog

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

logger = structlog.get_logger()

class ChatOrchestrator:
    """Clean orchestration of chat flow"""
    def __init__(self):
        """Initialize orchestrator with service dependencies"""
        ...
        # Attributes:
        # self.llm_caller = LLMCaller()
        # self.tool_executor = ToolExecutor()
        # self.rag_saver = RAGSaver()
    async def process_chat(self, request: ChatRequest, start_time: float) -> ChatResponse:
        """Main chat processing pipeline"""
        # Complex (119 lines)
        ...
    async def test_tools(self) -> dict:
        """Test tool execution system"""
        ...
```

## backend\services\code\docker.py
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

## backend\services\code\executor.py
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

## backend\services\code\__init__.py
**External deps:** docker, executor

```python
__all__ = ['CodeExecutor']
```

## backend\services\llm\client.py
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

## backend\services\llm\llm_caller.py
**External deps:** fastapi, structlog, utils.async_ollama

```python
import structlog
import asyncio
from typing import Optional, Tuple, List, Dict
from fastapi import HTTPException
from utils.async_ollama import ollama_client

logger = structlog.get_logger()

class LLMCaller:
    """Clean LLM abstraction layer"""
    def __init__(self, max_retries: int = 2, timeout: float = 60.0, retry_delay: float = 2.0):
        """Initialize LLM caller"""
        ...
        # Attributes:
        # self.max_retries = max_retries
        # self.timeout = timeout
        # self.retry_delay = retry_delay
    async def call(self, user_message: str, system_prompt: str, history: List[Dict], model: str, enable_reasoning: bool = False) -> Tuple[str, Optional[str], bool]:
        """Call LLM with automatic fallback logic"""
        # Complex (36 lines)
        ...
    async def _try_reasoning(self, user_message: str, history: List[Dict], system_prompt: str, model: str) -> Optional[Tuple[str, str, bool]]:
        """Attempt to use reasoning-enabled LLM"""
        # Complex (36 lines)
        ...
    async def _call_ollama(self, user_message: str, system_prompt: str, history: List[Dict], model: str) -> Tuple[str, None, bool]:
        """Call standard Ollama with retry logic"""
        # Complex (90 lines)
        ...
    def is_reasoning_available(self) -> bool:
        """Check if reasoning-enabled LLM is available"""
        ...
```

## backend\services\llm\prompt_builder.py
**External deps:** structlog

```python
from typing import List, Dict, Optional
import structlog

logger = structlog.get_logger()

class LLMPromptBuilder:
    """Builds prompts for LLM interactions with reasoning support."""
    def build_messages(self, user_message: str, system_prompt: Optional[str] = None, conversation_history: Optional[List[Dict[str, str]]] = None, enable_reasoning: bool = True) -> List[Dict[str, str]]:
        """Build complete message array for LLM."""
        # Complex (50 lines)
        ...
    def _build_system_prompt(self, custom_prompt: Optional[str], enable_reasoning: bool) -> str:
        """Construct system prompt with optional reasoning instructions."""
        ...
    def create_reasoning_prompt(self, task_description: str, context: Optional[str] = None) -> str:
        """Create a prompt optimized for reasoning tasks."""
        ...
    def format_conversation_history(self, history: List[tuple]) -> List[Dict[str, str]]:
        """Convert tuple-based history to message format."""
        ...

prompt_builder = LLMPromptBuilder()
```

## backend\services\llm\response_parser.py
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

## backend\services\llm\service.py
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

## backend\services\llm\__init__.py
**External deps:** caller, client, prompt_builder, response_parser, service

```python
__all__ = ['LLMCaller', 'llm_service']
```

## backend\services\memory\long_term.py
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

## backend\services\memory\manager.py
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

## backend\services\memory\short_term.py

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

## backend\services\memory\__init__.py
**External deps:** long_term, manager, short_term

```python
from .manager import MemoryManager, memory_manager
from .short_term import ShortTermMemory
from .long_term import LongTermMemory

__all__ = ['MemoryManager', 'memory_manager', 'ShortTermM...
```

## backend\services\plugins\base.py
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

## backend\services\plugins\registry.py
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

## backend\services\plugins\search\engines\duckduckgo.py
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

## backend\services\plugins\search\engines\__init__.py

```python
__all__ = []
```

## backend\services\plugins\search\plugin.py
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

## backend\services\plugins\__init__.py
**External deps:** base, registry, search.plugin, structlog

```python
from .base import Plugin, ToolPlugin, IntegrationPlugin
from .registry import PluginRegistry, plugin_registry

def load_plugins():
    """Load all available plugins"""
    ...

__all__ = ['Plugin', 'ToolPlugin', 'IntegrationPlugin', '...
```

## backend\services\rag\engine.py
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

## backend\services\rag\__init__.py
**External deps:** engine

```python
__all__ = ['RAGEngine']
```

## backend\services\tools\executor.py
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

## backend\services\tts\manager.py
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

## backend\services\tts\__init__.py
**External deps:** manager

```python
__all__ = ['TTSManager']
```

## backend\startup_banner.py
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

## backend\upgrade_script.py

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

## backend\utils\async_ollama.py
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

## backend\__init__.py
**External deps:** base, registry, search.plugin, structlog

```python
from .base import Plugin, ToolPlugin, IntegrationPlugin
from .registry import PluginRegistry, plugin_registry

def load_plugins():
    """Load all available plugins"""
    ...

__all__ = ['Plugin', 'ToolPlugin', 'IntegrationPlugin', '...
```

## frontend\src\App.js
**External deps:** react

```python
import React from 'react'
import Sidebar from './components/Layout/Sidebar'
import CodeTerminal from './components/Code/CodeTerminal'
import CodePanel from './components/Code/CodePanel'
import Header from './components/Header/Header'
import MessageList from './components/Chat/MessageList'
import ChatInput from './components/Chat/ChatInput'
import StatusMessages from './components/Common/StatusMessages'
import { useBackendHealth } from './hooks/useBackendHealth'
import { useModels } from './hooks/useModels'
import { useVoice } from './hooks/useVoice'
import { useChat } from './hooks/useChat'
import { useAppState } from './hooks/useAppState'
import { useAppEffects } from './hooks/useAppEffects'
import { renderMessageContent } from './utils/messageRenderer'
import { 
  createVoiceMessageHandler, 
  createStreamCompletionHandler 
} from './utils/voiceCallbacks'

function App() { // 155 lines }
const handleKeyPress = (e) => { }
const handleSendClick = () => { }

export default App
```

## frontend\src\App.test.js
**External deps:** @testing-library/react

```python
import { render, screen } from '@testing-library/react'
import App from './App'
```

## frontend\src\components\Chat\ChatInput.js
**External deps:** react

```python
import React, { useRef } from 'react'

function ChatInput({ 
  input, 
  setInput, 
  loading, 
  backendStatus, 
  isListening, 
  inCallMode,
  inputRef,
  handleKeyPress,
  handleSendClick,
  startVoiceInput,
  onFileSelect  
}) { // 121 lines }
const handleFileButtonClick = () => { }
const handleFileChange = (e) => { }

export default ChatInput
```

## frontend\src\components\Chat\MessageItem.js
**External deps:** react

```python
import React, { useState } from 'react'

function MessageItem({ message, renderMessageContent }) { // 69 lines }

export default MessageItem
```

## frontend\src\components\Chat\MessageList.js
**External deps:** react

```python
import React from 'react'
import MessageItem from './MessageItem'

function MessageList({ messages, loading, messagesEndRef, renderMessageContent }) { // 34 lines }

export default MessageList
```

## frontend\src\components\Code\CodePanel.js
**External deps:** react

```python
import React, { useState, useEffect, useRef } from 'react'

function CodePanel({ isOpen, onClose, code, language, title }) { // Tool calls: fetch: http:
        method:  }
const streamNextChunk = () => { // 16 lines }
const copyToClipboard = () => { }
const runCode = () => { // Tool calls: fetch: http:
        method:  }
const clearTerminal = () => { }
const skipStreaming = () => { }
const toggleEdit = () => { }
const saveCode = () => { }
const resetCode = () => { }
const installPackage = () => { // Tool calls: fetch: http:
        method:  }
const listInstalledPackages = () => { // 18 lines }
const highlightPython = (code) => { // 50 lines }

export default CodePanel
```

## frontend\src\components\Code\CodeTerminal.js
**External deps:** react

```python
import React, { useState, useRef, useEffect } from 'react'

function CodeTerminal({ isOpen, onClose }) { // Tool calls: fetch: http:
        method:  }

export default function CodeTerminal

const executeCode = () => { // Tool calls: fetch: http:
        method:  }
const clearTerminal = () => { }
const handleKeyPress = (e) => { }
```

## frontend\src\components\Code\index.js

```python
export 
export
```

## frontend\src\components\Common\StatusMessages.js
**External deps:** react

```python
import React from 'react'

function StatusMessages({ inCallMode, backendStatus, isListening }) { // 46 lines }

export default StatusMessages
```

## frontend\src\components\Header\Header.js
**External deps:** react

```python
import React from 'react'

function Header({
  toggleSidebar,
  models,
  selectedModel,
  setSelectedModel,
  loading,
  inCallMode,
  voiceEnabled,
  toggleVoice,
  toggleCallMode,
  backendStatus,
  setCodeTerminalOpen
}) { // 88 lines }

export default Header
```

## frontend\src\components\Layout\index.js

```python
export
```

## frontend\src\components\Layout\Sidebar.js
**External deps:** react

```python
import React from "react"

function Sidebar({ isOpen, toggleSidebar }) { // 22 lines }

export default function Sidebar
```

## frontend\src\hooks\useAppEffects.js
**External deps:** react

```python
import { useEffect } from 'react'

const useAppEffects = ({
  messages,
  loading,
  inCallMode,
  currentCode,
  scrollToBottom,
  focusInput,
  openCodePanel
}) => { // 22 lines }

export const useAppEffects
```

## frontend\src\hooks\useAppState.js
**External deps:** react

```python
import { useState, useRef } from 'react'

const useAppState = () => { // 52 lines }

export const useAppState

const closeCodePanel = () => { }
const scrollToBottom = () => { }
const focusInput = () => { }
```

## frontend\src\hooks\useBackendHealth.js
**External deps:** react

```python
import { useState, useEffect } from 'react'
import { healthService } from '../services/healthService'

const useBackendHealth = () => { // 24 lines }

export const useBackendHealth

const checkHealth = () => { }
```

## frontend\src\hooks\useChat.js
**External deps:** react

```python
import { useState, useRef, useEffect, useCallback } from 'react'
import { chatService } from '../services/chatService'

const extractCodeBlocks = (text) => { // 15 lines }
const removeCodeBlocks = (text) => { }
const useChat = (selectedModel) => { // 279 lines }

export const useChat

const streamText = (fullText, messageIndex, isMemoryCommand, reasoning, hasReasoning, onStreamComplete) => { // 71 lines }
const streamNextChunk = () => { // 45 lines }
const readFileContent = (file) => { }
const sendMessage = (messageText = null, onStreamComplete) => { // 107 lines }
```

## frontend\src\hooks\useModels.js
**External deps:** react

```python
import { useState, useEffect } from 'react'
import { modelService } from '../services/modelService'

const useModels = () => { // 36 lines }

export const useModels

const fetchModels = () => { // 19 lines }
```

## frontend\src\hooks\useVoice.js
**External deps:** react

```python
import { useState, useEffect, useRef } from 'react'
import VoiceManager from '../utils/voiceManager'

const useVoice = (onVoiceMessage) => { // 137 lines }

export const useVoice

const startVoiceInput = () => { // 26 lines }
const onResult = (transcript) => { }
const onError = (error) => { }
const startCallListening = () => { // 42 lines }
const onMessage = (transcript) => { }
const onError = (error) => { // 17 lines }
const toggleCallMode = () => { // 16 lines }
const toggleVoice = () => { }
const speak = (text, onComplete) => { }
```

## frontend\src\index.js
**External deps:** react, react-dom/client

```python
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import reportWebVitals from './reportWebVitals'
```

## frontend\src\reportWebVitals.js

```python
export default reportWebVitals
```

## frontend\src\services\agentService.js

```python
import api from './api'

export const agentService
```

## frontend\src\services\api.js
**External deps:** axios

```python
import axios from 'axios'

export default api
export
```

## frontend\src\services\chatService.js

```python
import api from './api'

export const chatService
```

## frontend\src\services\healthService.js

```python
import api from './api'

export const healthService
```

## frontend\src\services\modelService.js

```python
import api from './api'

export const modelService
```

## frontend\src\utils\messageRenderer.js
**External deps:** react

```python
import React from 'react'

const renderMessageContent = (content) => { }

export const renderMessageContent

const renderMessageWithMarkdown = (content) => { }

export const renderMessageWithMarkdown

const renderCodeBlock = (code, language) => { }

export const renderCodeBlock
```

## frontend\src\utils\voiceCallbacks.js

```python
const createVoiceMessageHandler = (setInput, sendMessage) => { }

export const createVoiceMessageHandler

const createStreamCompletionHandler = (voiceConfig) => { // 36 lines }

export const createStreamCompletionHandler

const shouldAutoPlayVoice = (voiceEnabled, inCallMode, isMemoryCommand) => { }

export const shouldAutoPlayVoice

const getVoiceRestartDelay = (voiceJustPlayed) => { }

export const getVoiceRestartDelay
```

## frontend\src\utils\voiceManager.js

```python
class VoiceManager {
  constructor() { // 25 lines }
  cleanTextForSpeech(text) { // 32 lines }
  if(!cleaned || cleaned.length < 3) { }
  if(cleaned.length > maxLength) { }
  speak(text, onEnd = null) { // Tool calls: fetch: ${this.backendUrl}/api/tts }
  if(!response.ok) { }
  catch(playError) { }
  catch(error) { }
  stopSpeaking() { }
  if(this._currentAudio) { }
  isSpeaking() { }
  isListeningLocked() { }
  wasRecentlySpeaking(timeWindowMs = 500) { }
  startListening(onResult, onError = null, continuous = false) { // 63 lines }
  if(!this.SpeechRecognition) { }
  if(this._listeningLocked) { }
  if(this.isInCallMode && continuous && !this._isTtsPlaying && !this._listeningLocked) { }
  if(this.isInCallMode && continuous) { }
  catch(err) { }
  stopListening() { }
  if(this.recognition) { }
  startCallMode(onMessage, onError = null, userDebounce = 1000) { // 44 lines }
  if(this._listeningLocked) { }
  if(onMessage) { // 18 lines }
  if(this.settings.autoSpeak && lmmResponse) { }
  if(this.isInCallMode) { }
  if(this.isInCallMode) { }
  endCallMode() { }
  isInCall() { }
  updateSettings(newSettings) { }
  getSettings() { }
  getVoices() { // Tool calls: fetch: ${this.backendUrl}/api/tts/voices }
  catch(error) { }
  setVoice(voiceName) { }
}

const handleTranscript = (transcript, confidence) => { // 36 lines }

export default VoiceManager
```