"""
File Content Extraction & Processing
Handles uploaded file content from chat messages
"""

import re
from typing import Optional, Dict, Tuple
import structlog

logger = structlog.get_logger()


def extract_file_content(message: str) -> Tuple[str, Optional[Dict[str, str]]]:
    """
    Extract uploaded file content from message.
    
    Args:
        message: The raw message containing potential file content
        
    Returns:
        Tuple of (clean_message, file_info_dict or None)
        
    Example:
        >>> msg = "Hello <uploaded_file>Filename: test.py\nContent:\nprint('hi')</uploaded_file>"
        >>> clean_msg, file_info = extract_file_content(msg)
        >>> print(clean_msg)
        "Hello"
        >>> print(file_info['filename'])
        "test.py"
    """
    file_pattern = r'<uploaded_file>(.*?)</uploaded_file>'
    match = re.search(file_pattern, message, re.DOTALL)
    
    if not match:
        return message, None
    
    file_block = match.group(1).strip()
    clean_message = message.replace(match.group(0), '').strip()
    
    # Parse file metadata
    file_info = _parse_file_metadata(file_block)
    
    if file_info:
        logger.info(
            "file_content_extracted",
            filename=file_info.get('filename', 'unknown'),
            size=file_info.get('size', 'unknown'),
            content_length=len(file_info.get('content', ''))
        )
    
    return clean_message, file_info if file_info else None


def _parse_file_metadata(file_block: str) -> Dict[str, str]:
    """
    Parse file metadata from file block string.
    
    Args:
        file_block: The content inside <uploaded_file> tags
        
    Returns:
        Dictionary with filename, type, size, and content
    """
    file_info = {}
    
    filename_match = re.search(r'Filename:\s*(.+)', file_block)
    type_match = re.search(r'Type:\s*(.+)', file_block)
    size_match = re.search(r'Size:\s*(.+)', file_block)
    content_match = re.search(r'Content:\n(.*)', file_block, re.DOTALL)
    
    if filename_match:
        file_info['filename'] = filename_match.group(1).strip()
    if type_match:
        file_info['type'] = type_match.group(1).strip()
    if size_match:
        file_info['size'] = size_match.group(1).strip()
    if content_match:
        file_info['content'] = content_match.group(1).strip()
    
    return file_info


def format_file_for_llm(file_info: Dict[str, str], user_message: str) -> str:
    """
    Format file content for LLM consumption.
    
    Args:
        file_info: Dictionary containing file metadata and content
        user_message: The user's message (without file tags)
        
    Returns:
        Formatted message with file content for LLM
    """
    formatted_message = user_message + f"""

📎 **Uploaded File Content:**

**Filename:** `{file_info.get('filename', 'unknown')}`

```
{file_info.get('content', '')}
```
"""
    return formatted_message


def get_file_context_prompt(file_info: Dict[str, str]) -> str:
    """
    Generate system prompt addition for file handling.
    
    Args:
        file_info: Dictionary containing file metadata
        
    Returns:
        System prompt text to add when file is present
    """
    return f"""

📎 FILE UPLOAD DETECTED:
The user has uploaded a file with the following details:
- Filename: {file_info.get('filename', 'unknown')}
- Type: {file_info.get('type', 'text/plain')}
- Size: {file_info.get('size', 'unknown')}

The file content is provided below. Analyze it carefully and respond to the user's request.

CRITICAL: When writing code that processes this file, DO NOT try to read from disk. 
The file content is already provided in the context. Use the content directly.
"""