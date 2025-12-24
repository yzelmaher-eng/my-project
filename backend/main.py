"""
JARVIS AI Backend - Main Entry Point (REFACTORED)
Minimal orchestration - delegates to specialized modules
"""

import uvicorn
import logging
import warnings

# ============================================
# SUPPRESS NOISE FIRST
# ============================================
warnings.filterwarnings("ignore")
logging.basicConfig(level=logging.ERROR, format='')

for logger_name in ['chromadb', 'httpx', 'httpcore', 'uvicorn', 'uvicorn.access']:
    logging.getLogger(logger_name).setLevel(logging.CRITICAL)

# ============================================
# NOW IMPORT (after suppressing noise)
# ============================================
from app_factory import create_app
from startup_banner import print_simple_startup
from config import config, agent_manager, rag

# ============================================
# CREATE APP
# ============================================
app = create_app()

# ============================================
# START SERVER
# ============================================
if __name__ == "__main__":
    # Print clean startup banner
    print_simple_startup({
        'version': '2.5',
        'port': 8000,
        'rag_messages': rag.collection.count(),
        'agents_loaded': len(agent_manager.agents),
        'embedding_model': config['rag']['ollama_model']
    })
    
    # Run server with minimal logging
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="error",
        access_log=False,
        log_config=None
    )