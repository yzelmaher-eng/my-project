"""
LLM Prompt Builder
Constructs prompts with reasoning capabilities
"""

from typing import List, Dict, Optional
import structlog

logger = structlog.get_logger()


class LLMPromptBuilder:
    """
    Builds prompts for LLM interactions with reasoning support.
    Handles system prompts, conversation history, and reasoning templates.
    """
    
    # Default reasoning template (for when tools are NOT enabled)
    REASONING_TEMPLATE = """CRITICAL: Structure your response in this exact format:

<thinking>
[Your step-by-step reasoning process here:
- What type of request is this? (automation/coding/chat/etc.)
- What information do I need?
- What's my approach?]
</thinking>

<answer>
[Your final response to the user here]
</answer>

ALWAYS use both <thinking> and <answer> tags in your response."""
    
    # 🔥 NEW: Template when tools ARE enabled
    REASONING_WITH_TOOLS_TEMPLATE = """When you need to use a tool, respond with JSON format ONLY:
```json
{
  "tool": "tool_name",
  "arguments": {
    "arg1": "value1"
  }
}
```

When you have all the information needed, provide your final answer directly without JSON or special tags."""
    
    DEFAULT_SYSTEM_PROMPT = "You are a helpful AI assistant."
    
    def build_messages(
        self,
        user_message: str,
        system_prompt: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        enable_reasoning: bool = True,
        tools_available: bool = False  # 🔥 NEW parameter
    ) -> List[Dict[str, str]]:
        """
        Build complete message array for LLM.
        
        Args:
            user_message: The user's input
            system_prompt: Optional custom system prompt
            conversation_history: Previous messages
            enable_reasoning: Whether to inject reasoning instructions
            tools_available: Whether tools are available for this request
            
        Returns:
            List of message dicts ready for LLM API
        """
        messages = []
        
        # Build system prompt
        system_content = self._build_system_prompt(
            system_prompt, 
            enable_reasoning,
            tools_available  # 🔥 Pass tools flag
        )
        
        messages.append({
            "role": "system",
            "content": system_content
        })
        
        # Add conversation history
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add current user message
        messages.append({
            "role": "user",
            "content": user_message
        })
        
        logger.debug(
            "prompt_built",
            message_count=len(messages),
            has_history=bool(conversation_history),
            reasoning_enabled=enable_reasoning,
            tools_available=tools_available  # 🔥 Log tools flag
        )
        
        return messages
    
    def _build_system_prompt(
        self, 
        custom_prompt: Optional[str],
        enable_reasoning: bool,
        tools_available: bool = False  # 🔥 NEW parameter
    ) -> str:
        """
        Construct system prompt with optional reasoning instructions.
        
        Args:
            custom_prompt: User-provided system prompt
            enable_reasoning: Whether to add reasoning template
            tools_available: Whether tools are available
            
        Returns:
            Complete system prompt
        """
        base_prompt = custom_prompt or self.DEFAULT_SYSTEM_PROMPT
        
        if not enable_reasoning:
            return base_prompt
        
        # 🔥 NEW: Choose template based on whether tools are available
        if tools_available:
            # Use tool-compatible template (no XML tags)
            return f"""{base_prompt}

{self.REASONING_WITH_TOOLS_TEMPLATE}"""
        else:
            # Use standard reasoning template (with XML tags)
            return f"""{base_prompt}

{self.REASONING_TEMPLATE}"""
    
    def create_reasoning_prompt(
        self,
        task_description: str,
        context: Optional[str] = None
    ) -> str:
        """
        Create a prompt optimized for reasoning tasks.
        
        Args:
            task_description: What the LLM should do
            context: Additional context or constraints
            
        Returns:
            Formatted reasoning prompt
        """
        prompt_parts = [task_description]
        
        if context:
            prompt_parts.append(f"\nContext: {context}")
        
        prompt_parts.append(
            "\n\nThink through this step-by-step before providing your answer."
        )
        
        return "\n".join(prompt_parts)
    
    def format_conversation_history(
        self,
        history: List[tuple]
    ) -> List[Dict[str, str]]:
        """
        Convert tuple-based history to message format.
        
        Args:
            history: List of (role, content) tuples
            
        Returns:
            List of message dicts
        """
        return [
            {"role": role, "content": content}
            for role, content in history
        ]


# Global builder instance
prompt_builder = LLMPromptBuilder()