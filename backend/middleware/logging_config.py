"""
Structured JSON Logging with Structlog
Replaces print() statements with proper logging
"""

import structlog
import logging
import sys
from datetime import datetime

def setup_logging():
    """
    Configure structlog for JSON output
    Makes logs machine-readable and searchable
    """
    
    # Configure structlog processors
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer()
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )
    
    # Configure standard logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=logging.INFO,
    )
    
    # Create root logger
    logger = structlog.get_logger()
    logger.info("logging_initialized", timestamp=datetime.utcnow().isoformat())
    
    return logger

# Initialize on import
logger = setup_logging()