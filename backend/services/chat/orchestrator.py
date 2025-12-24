"""
Chat Orchestrator Service - Clean business logic layer
WITH LLM FUNCTION CALLING (LLM decides when to search!)
"""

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
    """
    Clean orchestration of chat flow with LLM function calling
    
    Responsibilities:
    - Coordinate request flow
    - Provide tools to LLM (LLM decides when to use them!)
    - Execute tool calls requested by LLM
    - Build final response
    
    Does NOT:
    - Decide when to search (LLM decides!)
    - Handle HTTP routing (that's api/chat.py)
    - Implement LLM logic (that's services/llm/)
    """
    
    def __init__(self):
        """Initialize orchestrator with service dependencies"""
        self.llm_caller = LLMCaller()
        self.tool_executor = ToolExecutor()
        self.rag_saver = RAGSaver()
    
    async def process_chat(
        self,
        request: ChatRequest,
        start_time: float
    ) -> ChatResponse:
        """
        Main chat processing pipeline with LLM function calling
        
        Flow:
        1. Extract file content (if present)
        2. Build context (system prompt + history + RAG)
        3. Get available tools (search, etc.)
        4. Call LLM with tools → LLM decides if it needs to search!
        5. If LLM calls a tool, execute it and call LLM again
        6. Execute code tools (if enabled)
        7. Save to memory and RAG
        8. Return structured response
        
        Args:
            request: Chat request with user message and settings
            start_time: Request start timestamp for metrics
        
        Returns:
            ChatResponse with AI reply and metadata
        """
        
        # === STEP 1: Extract File Content ===
        clean_message, file_info = extract_file_content(request.message.strip())
        has_file = file_info is not None
        
        logger.info(
            "chat_request",
            conversation_id=request.conversation_id,
            message_length=len(clean_message),
            model=request.model,
            has_file=has_file,
            enable_tools=request.enable_tools,
            enable_reasoning=request.enable_reasoning
        )
        
        # === STEP 2: Build Context ===
        system_prompt, rag_context, rag_sources = await build_full_context(
            user_message=clean_message,
            conversation_id=request.conversation_id,
            prompt_style=request.prompt_style,
            enable_tools=request.enable_tools,
            use_rag=request.use_rag,
            has_file=has_file,
            file_info=file_info
        )
        
        # Get conversation history from memory
        history = memory_manager.get_conversation_history(request.conversation_id)
        
        # Format message with file content if present
        final_message = clean_message
        if has_file:
            final_message = format_file_for_llm(file_info, clean_message)
        
        # === STEP 3: Get Available Tools ===
        # 🔥 NEW: Get tool schemas from plugin registry
        tools = plugin_registry.get_tool_schemas() if request.enable_tools else None
        
        if tools:
            logger.info("tools_available", count=len(tools), tools=[t["function"]["name"] for t in tools])
        
        # === STEP 4: Call LLM with Tools ===
        # 🔥 LLM DECIDES if it needs to search!
        ai_response, reasoning_text, has_reasoning, llm_tool_calls = await self.llm_caller.call(
            user_message=final_message,
            system_prompt=system_prompt,
            history=history,
            model=request.model,
            enable_reasoning=request.enable_reasoning,
            tools=tools  # 🔥 NEW: Pass tools to LLM
        )
        
        logger.info(
            "llm_response_received",
            response_length=len(ai_response),
            has_reasoning=has_reasoning,
            llm_tool_calls=len(llm_tool_calls)
        )
        
        # === STEP 5: Execute LLM Tool Calls ===
        # 🔥 NEW: If LLM called a tool (like search), execute it
        tool_results = []
        if llm_tool_calls:
            for tool_call in llm_tool_calls:
                result = await self._execute_llm_tool_call(tool_call)
                tool_results.append(result)
                
                # If search was successful, add results to context and call LLM again
                if result["success"] and tool_call["name"] == "search_web":
                    search_results = result["data"]["results"]
                    search_context = self._format_search_results(search_results)
                    
                    # Update system prompt with search results
                    system_prompt += f"\n\n{search_context}"
                    
                    # Call LLM again with search results
                    logger.info("calling_llm_again_with_search_results")
                    ai_response, reasoning_text, has_reasoning, _ = await self.llm_caller.call(
                        user_message=f"Based on the search results provided, {final_message}",
                        system_prompt=system_prompt,
                        history=history,
                        model=request.model,
                        enable_reasoning=request.enable_reasoning
                    )
        
        # === STEP 6: Execute Code Tools (if enabled) ===
        code_tool_calls = []
        if request.enable_tools and not llm_tool_calls:
            ai_response, code_tool_calls = await self.tool_executor.execute_if_present(
                ai_response
            )
            
            if code_tool_calls:
                logger.info("code_tools_executed", count=len(code_tool_calls))
        
        # === STEP 7: Save to Memory and RAG ===
        memory_manager.add_message(request.conversation_id, "user", clean_message)
        memory_manager.add_message(request.conversation_id, "assistant", ai_response)
        
        if config["rag"]["save_every_message"]:
            asyncio.create_task(
                self.rag_saver.save(
                    clean_message,
                    ai_response,
                    request.conversation_id
                )
            )
        
        # === STEP 8: Build Response ===
        response_time = (time.time() - start_time) * 1000
        
        # Combine all tool calls
        all_tool_calls = tool_results + code_tool_calls
        
        logger.info(
            "chat_completed",
            response_time_ms=response_time,
            had_file=has_file,
            tool_calls=len(all_tool_calls),
            has_reasoning=has_reasoning,
            llm_decided_to_search=len(llm_tool_calls) > 0
        )
        
        return ChatResponse(
            response=ai_response,
            model=request.model,
            rag_used=bool(rag_context),
            rag_sources=rag_sources,
            response_time_ms=response_time,
            tool_calls=all_tool_calls if all_tool_calls else None,
            tool_iterations=len(all_tool_calls),
            reasoning=reasoning_text if has_reasoning else None,
            has_reasoning=has_reasoning
        )
    
    # ========================================
    # 🔥 NEW: TOOL EXECUTION METHODS
    # ========================================
    
    async def _execute_llm_tool_call(self, tool_call: dict) -> dict:
        """
        Execute a tool call requested by LLM
        
        Args:
            tool_call: {
                "name": "search_web",
                "arguments": {"query": "...", ...}
            }
        
        Returns:
            Tool execution result
        """
        tool_name = tool_call["name"]
        arguments = tool_call["arguments"]
        
        logger.info(
            "executing_llm_tool_call",
            tool=tool_name,
            arguments=arguments
        )
        
        try:
            # Map tool name to plugin name
            plugin_name = self._map_tool_to_plugin(tool_name)
            
            if not plugin_name:
                return {
                    "success": False,
                    "error": f"Unknown tool: {tool_name}",
                    "tool": tool_name
                }
            
            # Execute plugin
            result = await plugin_registry.execute_plugin(
                plugin_name=plugin_name,
                query=arguments.get("query", ""),
                **arguments
            )
            
            # Add tool name to result
            result["tool"] = tool_name
            result["arguments"] = arguments
            
            return result
        
        except Exception as e:
            logger.error(
                "tool_execution_failed",
                tool=tool_name,
                error=str(e),
                exc_info=True
            )
            
            return {
                "success": False,
                "error": str(e),
                "tool": tool_name,
                "arguments": arguments
            }
    
    def _map_tool_to_plugin(self, tool_name: str) -> Optional[str]:
        """
        Map LLM tool name to plugin name
        
        Args:
            tool_name: Tool name from LLM (e.g., "search_web")
        
        Returns:
            Plugin name (e.g., "search") or None
        """
        tool_to_plugin = {
            "search_web": "search",
            # Add more mappings as you add plugins
            # "send_email": "email",
            # "get_weather": "weather",
        }
        
        return tool_to_plugin.get(tool_name)
    
    def _format_search_results(self, results: list) -> str:
        """
        Format search results for LLM context
        
        Args:
            results: List of search results
        
        Returns:
            Formatted string for system prompt
        """
        if not results:
            return ""
        
        context = "\n\n🔍 WEB SEARCH RESULTS:\n"
        context += "Use these search results to provide accurate, up-to-date information.\n\n"
        
        for idx, result in enumerate(results[:5], 1):
            context += f"[{idx}] {result['title']}\n"
            context += f"URL: {result['url']}\n"
            context += f"Summary: {result['snippet']}\n\n"
        
        return context
    
    async def test_tools(self) -> dict:
        """
        Test tool execution system
        
        Returns:
            Test results from tool executor
        """
        return await self.tool_executor.test_execution()