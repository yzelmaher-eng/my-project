"""
Agent Registry
Manages CRUD operations for agents
"""

from typing import Dict, List, Optional
import structlog
from services.agents.models import Agent, AgentType, AgentStatus
from services.agents.storage import agent_storage

logger = structlog.get_logger()


class AgentRegistry:
    """
    Central registry for agent CRUD operations.
    Handles creation, retrieval, deletion, and querying.
    """
    
    def __init__(self):
        self.agents: Dict[str, Agent] = {}
        self._load_from_storage()
        self._ensure_jarvis_exists()
    
    def _load_from_storage(self):
        """Load agents from persistent storage"""
        self.agents = agent_storage.load_agents()
    
    def _save_to_storage(self):
        """Save agents to persistent storage"""
        agent_storage.save_agents(self.agents)
    
    def _ensure_jarvis_exists(self):
        """Initialize default JARVIS agent if not exists"""
        jarvis_exists = any(
            agent.agent_type == AgentType.JARVIS
            for agent in self.agents.values()
        )
        
        if not jarvis_exists:
            jarvis = self.create_agent(AgentType.JARVIS, "llama3.1:latest")
            logger.info("jarvis_initialized", agent_id=jarvis.agent_id)
    
    def create_agent(
        self,
        agent_type: AgentType,
        model: str = "llama3.1:latest",
        system_prompt: Optional[str] = None,
        tools: Optional[List[str]] = None
    ) -> Agent:
        """
        Create a new agent.
        
        Args:
            agent_type: Type of agent to create
            model: LLM model to use
            system_prompt: Custom system prompt
            tools: List of tool names agent can use
            
        Returns:
            Created Agent instance
        """
        agent = Agent(
            agent_type=agent_type,
            model=model,
            system_prompt=system_prompt
        )
        
        if tools:
            agent.tools = tools
        
        self.agents[agent.agent_id] = agent
        self._save_to_storage()
        
        logger.info(
            "agent_created",
            agent_id=agent.agent_id,
            agent_type=agent_type.value
        )
        
        return agent
    
    def get_agent(self, agent_id: str) -> Optional[Agent]:
        """
        Get agent by ID.
        
        Args:
            agent_id: Agent identifier
            
        Returns:
            Agent instance or None if not found
        """
        return self.agents.get(agent_id)
    
    def get_agents_by_type(self, agent_type: AgentType) -> List[Agent]:
        """
        Get all agents of a specific type.
        
        Args:
            agent_type: Type to filter by
            
        Returns:
            List of matching agents
        """
        return [
            agent for agent in self.agents.values()
            if agent.agent_type == agent_type
        ]
    
    def get_agents_by_status(self, status: AgentStatus) -> List[Agent]:
        """
        Get all agents with a specific status.
        
        Args:
            status: Status to filter by
            
        Returns:
            List of matching agents
        """
        return [
            agent for agent in self.agents.values()
            if agent.status == status
        ]
    
    def get_jarvis(self) -> Optional[Agent]:
        """Get the JARVIS agent"""
        jarvis_agents = self.get_agents_by_type(AgentType.JARVIS)
        return jarvis_agents[0] if jarvis_agents else None
    
    def get_available_agents(self) -> List[Agent]:
        """Get all agents that are idle or waiting"""
        return [
            agent for agent in self.agents.values()
            if agent.status in [AgentStatus.IDLE, AgentStatus.WAITING]
        ]
    
    def get_working_agents(self) -> List[Agent]:
        """Get all agents currently working"""
        return self.get_agents_by_status(AgentStatus.WORKING)
    
    def delete_agent(self, agent_id: str) -> bool:
        """
        Delete an agent.
        
        Args:
            agent_id: Agent to delete
            
        Returns:
            True if deleted, False if not found or protected
        """
        if agent_id not in self.agents:
            logger.warning("agent_not_found", agent_id=agent_id)
            return False
        
        agent = self.agents[agent_id]
        
        # Don't allow deleting JARVIS
        if agent.agent_type == AgentType.JARVIS:
            logger.warning("jarvis_delete_blocked", agent_id=agent_id)
            return False
        
        del self.agents[agent_id]
        self._save_to_storage()
        
        logger.info("agent_deleted", agent_id=agent_id)
        return True
    
    def get_all_agents(self) -> List[Agent]:
        """Get all agents"""
        return list(self.agents.values())
    
    def get_agent_count(self) -> int:
        """Get total number of agents"""
        return len(self.agents)
    
    def get_agent_with_least_load(
        self,
        agent_type: AgentType
    ) -> Optional[Agent]:
        """
        Get the agent of a specific type with the least current load.
        
        Args:
            agent_type: Type of agent to find
            
        Returns:
            Agent with least load or None if none available
        """
        available = [
            agent for agent in self.get_agents_by_type(agent_type)
            if agent.status in [AgentStatus.IDLE, AgentStatus.WAITING]
        ]
        
        if not available:
            return None
        
        # Return agent with fewest completed tasks
        return min(available, key=lambda a: a.metrics["tasks_completed"])
    
    def assign_tools_to_agent(self, agent_id: str, tools: List[str]):
        """
        Assign tools to an agent.
        
        Args:
            agent_id: Agent to update
            tools: List of tool names
        """
        agent = self.get_agent(agent_id)
        if agent:
            agent.tools = tools
            self._save_to_storage()
            logger.info(
                "agent_tools_updated",
                agent_id=agent_id,
                tool_count=len(tools)
            )


# Global registry instance
agent_registry = AgentRegistry()