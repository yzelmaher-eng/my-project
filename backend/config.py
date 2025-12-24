"""
Configuration and System Initialization

- Loads config.json
- Defines absolute, safe paths
- Initializes all core managers (Memory, RAG, Code, TTS, Agents)
- GUARANTEES no duplicate backend/backend folders
"""

from pathlib import Path
import json

# ============================================================
# 🔥 IMPORTS
# ============================================================
from services.agents import AgentManager
from services.rag import RAGEngine
from services.code import CodeExecutor
from services.tts import TTSManager
from services.memory import memory_manager  # Core refactored memory

# ============================================================
# ABSOLUTE PATH DEFINITIONS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CHROMA_DIR = DATA_DIR / "chroma_db"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
CHROMA_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# CONFIG LOADING
# ============================================================

def load_config():
    config_path = BASE_DIR / "config.json"

    if config_path.exists():
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # Default fallback
    return {
        "system_prompts": {
            "default": {
                "name": "JARVIS Default",
                "prompt": (
                    "You are JARVIS, an advanced AI assistant. "
                    "Keep responses concise, accurate, and helpful."
                )
            }
        },
        "default_model": "llama3.1:latest",
        "default_prompt_style": "default",
        "rag": {
            "collection_name": "messages",
            "ollama_model": "nomic-embed-text:latest",
            "top_k": 5,
            "save_every_message": True
        }
    }

config = load_config()

# ============================================================
# MEMORY WRAPPER (FOR BACKWARD COMPATIBILITY)
# ============================================================

class MemoryManager:
    """Compatibility wrapper for old MemoryManager interface"""
    
    @staticmethod
    def add_personal_info(info: str) -> str:
        return memory_manager.add_personal_info(info)
    
    @staticmethod
    def clear_personal_info() -> str:
        return memory_manager.clear_personal_info()
    
    @staticmethod
    def get_personal_info_context() -> str:
        return memory_manager.long_term.get_context_for_llm()
    
    @staticmethod
    def get_memory_summary() -> dict:
        return memory_manager.long_term.get_summary()
    
    @staticmethod
    def _load():
        return memory_manager.long_term.get_all()

class ConversationManager:
    """Compatibility wrapper for old ConversationManager interface"""
    
    @staticmethod
    def add_message(conversation_id: str, role: str, content: str):
        return memory_manager.add_message(conversation_id, role, content)
    
    @staticmethod
    def get_conversation_history(conversation_id: str):
        return memory_manager.get_conversation_history(conversation_id)
    
    @staticmethod
    def clear_conversation(conversation_id: str):
        return memory_manager.clear_conversation(conversation_id)

# ============================================================
# SYSTEM SINGLETONS
# ============================================================

memory = MemoryManager()  # <-- FIXED: wrapper instance
conversations = memory
conversation_manager = memory
personal_memory = memory

rag = RAGEngine(
    persist_directory=str(CHROMA_DIR),
    embedding_model=config["rag"]["ollama_model"],
    collection_name=config["rag"]["collection_name"]
)

code_executor = CodeExecutor()
tts = TTSManager()
agent_manager = AgentManager()

# ============================================================
# STARTUP DIAGNOSTICS
# ============================================================

print("✅ All systems initialized successfully")
print(f"📂 Base Dir      : {BASE_DIR}")
print(f"📂 Data Dir      : {DATA_DIR}")
print(f"📂 Chroma Dir    : {CHROMA_DIR}")

memory_entries = memory_manager.long_term.get_all()
memory_count = len(memory_entries)

print(f"📝 Memory Entries: {memory_count}")
print(f"🔍 RAG Model     : {config['rag']['ollama_model']}")
print(f"🤖 Agents Loaded : {len(agent_manager.agents)}")
print("🚀 Backend ready")
