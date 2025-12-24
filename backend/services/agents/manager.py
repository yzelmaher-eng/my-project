"""
Agent Manager (Orchestrator)
Thin coordination layer over specialized agent services
"""

from typing import Dict, List, Optional
import structlog
from services.agents.models import Agent, AgentType, AgentStatus
from services.agents.registry import agent_registry
from services.agents.lifecycle import agent_lifecycle
from services.agents.memory import agent_memory
from services.agents.metrics import agent_metrics

logger = structlog.get_logger()


class AgentManager:
    """
    High-level agent management orchestrator.
    Delegates to specialized services for specific operations.
    """
    
    # === Agent CRUD Operations ===
    
    def create_agent(
        self,
        agent_type: AgentType,
        model: str = "llama3.1:latest",
        system_prompt: Optional[str] = None,
        tools: Optional[List[str]] = None
    ) -> Agent:
        """Create a new agent"""
        return agent_registry.create_agent(
            agent_type, model, system_prompt, tools
        )
    
    def get_agent(self, agent_id: str) -> Optional[Agent]:
        """Get agent by ID"""
        return agent_registry.get_agent(agent_id)
    
    def delete_agent(self, agent_id: str) -> bool:
        """Delete an agent (cannot delete JARVIS)"""
        return agent_registry.delete_agent(agent_id)
    
    def get_all_agents_summary(self) -> Dict:
        """Get summary of all agents"""
        all_agents = agent_registry.get_all_agents()
        
        return {
            "total_agents": len(all_agents),
            "by_type": {
                agent_type.value: len(agent_registry.get_agents_by_type(agent_type))
                for agent_type in AgentType
            },
            "by_status": {
                status.value: len(agent_registry.get_agents_by_status(status))
                for status in AgentStatus
            },
            "agents": [agent.to_dict() for agent in all_agents]
        }
    
    # === Agent Querying ===
    
    def get_agents_by_type(self, agent_type: AgentType) -> List[Agent]:
        """Get all agents of a specific type"""
        return agent_registry.get_agents_by_type(agent_type)
    
    def get_jarvis(self) -> Optional[Agent]:
        """Get the JARVIS agent"""
        return agent_registry.get_jarvis()
    
    def get_available_agents(self) -> List[Agent]:
        """Get all idle/waiting agents"""
        return agent_registry.get_available_agents()
    
    def get_working_agents(self) -> List[Agent]:
        """Get all working agents"""
        return agent_registry.get_working_agents()
    
    def get_agent_with_least_load(
        self,
        agent_type: AgentType
    ) -> Optional[Agent]:
        """Get agent of type with least load"""
        return agent_registry.get_agent_with_least_load(agent_type)
    
    def assign_tools_to_agent(self, agent_id: str, tools: List[str]):
        """Assign tools to an agent"""
        agent_registry.assign_tools_to_agent(agent_id, tools)
    
    # === Agent Lifecycle ===
    
    def update_agent_status(
        self,
        agent_id: str,
        status: AgentStatus,
        current_task: Optional[str] = None
    ):
        """Update agent status"""
        agent_lifecycle.update_status(agent_id, status, current_task)
    
    def assign_task(self, agent_id: str, task_description: str) -> bool:
        """Assign task to agent"""
        return agent_lifecycle.assign_task(agent_id, task_description)
    
    def complete_task(self, agent_id: str, success: bool = True) -> bool:
        """Mark task as completed"""
        return agent_lifecycle.complete_task(agent_id, success)
    
    # === Agent Memory ===
    
    def add_to_agent_memory(
        self,
        agent_id: str,
        role: str,
        content: str,
        metadata: Optional[Dict] = None
    ):
        """Add message to agent's memory"""
        agent_memory.add_message(agent_id, role, content, metadata)
    
    def get_agent_memory(
        self,
        agent_id: str,
        last_n: int = 10
    ) -> List[Dict]:
        """Get agent's recent memory"""
        return agent_memory.get_messages(agent_id, last_n)
    
    def clear_agent_memory(self, agent_id: str):
        """Clear agent's memory"""
        agent_memory.clear_memory(agent_id)
    
    # === Agent Metrics ===
    
    def update_agent_metrics(
        self,
        agent_id: str,
        task_completed: bool = False,
        tokens_used: int = 0,
        response_time: float = 0.0
    ):
        """Update agent performance metrics"""
        agent_metrics.record_task_completion(
            agent_id,
            success=task_completed,
            tokens_used=tokens_used,
            response_time=response_time
        )
    
    def get_agent_metrics(self, agent_id: str) -> Dict:
        """Get agent's current metrics"""
        return agent_metrics.get_metrics(agent_id)
    
    def get_agent_performance_summary(self, agent_id: str) -> Dict:
        """Get comprehensive performance summary"""
        return agent_metrics.get_performance_summary(agent_id)
    
    # === Backward Compatibility ===
    
    @property
    def agents(self) -> Dict[str, Agent]:
        """
        Get all agents dict (backward compatibility).
        Direct access to internal registry.
        """
        return agent_registry.agents


# Global manager instance
agent_manager = AgentManager()