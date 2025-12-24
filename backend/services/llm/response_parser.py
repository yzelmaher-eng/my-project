"""
LLM Response Parser
Handles extraction of structured data from LLM responses
"""

from typing import Tuple
import structlog

logger = structlog.get_logger()


class LLMResponseParser:
    """
    Parses LLM responses to extract reasoning and answers.
    Supports multiple parsing strategies with fallbacks.
    """
    
    def parse(self, response: str) -> Tuple[str, str]:
        """
        Parse response to extract reasoning and answer.
        
        Args:
            response: Full response from LLM
            
        Returns:
            Tuple of (reasoning, answer)
        """
        # Strategy 1: Try XML-style tags
        reasoning, answer = self._parse_xml_tags(response)
        
        if reasoning or answer:
            logger.debug("parse_strategy_used", strategy="xml_tags")
            return reasoning, answer
        
        # Strategy 2: Try pattern-based splitting
        reasoning, answer = self._parse_patterns(response)
        
        if reasoning:
            logger.debug("parse_strategy_used", strategy="patterns")
            return reasoning, answer
        
        # Strategy 3: Fallback - treat entire response as answer
        logger.debug("parse_strategy_used", strategy="fallback")
        return "", response
    
    def _parse_xml_tags(self, response: str) -> Tuple[str, str]:
        """
        Extract content from <thinking> and <answer> tags.
        
        Args:
            response: Full response text
            
        Returns:
            Tuple of (reasoning, answer)
        """
        reasoning = ""
        answer = ""
        
        # Extract <thinking> content
        if "<thinking>" in response and "</thinking>" in response:
            thinking_start = response.find("<thinking>") + len("<thinking>")
            thinking_end = response.find("</thinking>")
            reasoning = response[thinking_start:thinking_end].strip()
        
        # Extract <answer> content
        if "<answer>" in response and "</answer>" in response:
            answer_start = response.find("<answer>") + len("<answer>")
            answer_end = response.find("</answer>")
            answer = response[answer_start:answer_end].strip()
        
        return reasoning, answer
    
    def _parse_patterns(self, response: str) -> Tuple[str, str]:
        """
        Parse using common reasoning patterns.
        
        Args:
            response: Full response text
            
        Returns:
            Tuple of (reasoning, answer)
        """
        reasoning = ""
        answer = ""
        
        response_lower = response.lower()
        
        # Check for explicit reasoning indicators
        reasoning_indicators = [
            "let me think",
            "thinking:",
            "reasoning:",
            "analysis:"
        ]
        
        has_reasoning = any(ind in response_lower for ind in reasoning_indicators)
        
        if has_reasoning:
            # Try splitting on double newline (common separator)
            parts = response.split("\n\n", 1)
            if len(parts) == 2:
                reasoning = parts[0].strip()
                answer = parts[1].strip()
            else:
                # Single block - treat as answer
                answer = response.strip()
        
        return reasoning, answer
    
    def validate_response(self, reasoning: str, answer: str) -> bool:
        """
        Validate that parsing produced meaningful output.
        
        Args:
            reasoning: Extracted reasoning text
            answer: Extracted answer text
            
        Returns:
            True if response is valid
        """
        # At minimum, we should have an answer
        if not answer or len(answer.strip()) == 0:
            return False
        
        # Reasoning is optional but should be substantial if present
        if reasoning and len(reasoning.strip()) < 10:
            logger.warning("short_reasoning", length=len(reasoning))
        
        return True


# Global parser instance
response_parser = LLMResponseParser()