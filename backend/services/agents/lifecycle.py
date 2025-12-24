"""
Agent Lifecycle
Manages agent state transitions and task assignments
"""

from datetime import datetime
from typing import Optional
import structlog
from services.agents.models import AgentStatus
from services.agents.registry import agent_registry
from services.agents.storage import agent_storage

logger = structlog.get_logger()


class AgentLifecycle:
    """
    Manages agent state transitions and lifecycle events.
    Handles status updates and task assignments.
    """
    
    def update_status(
        self,
        agent_id: str,
        status: AgentStatus,
        current_task: Optional[str] = None
    ) -> bool:
        """
        Update agent status.
        
        Args:
            agent_id: Agent to update
            status: New status
            current_task: Optional task description
            
        Returns:
            True if updated successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            logger.warning("agent_not_found", agent_id=agent_id)
            return False
        
        old_status = agent.status
        agent.status = status
        agent.last_activity = datetime.now().isoformat()
        
        if current_task is not None:
            agent.current_task = current_task
        
        # Clear current task when going to idle/completed/failed
        if status in [AgentStatus.IDLE, AgentStatus.COMPLETED, AgentStatus.FAILED]:
            agent.current_task = None
        
        agent_storage.save_agents(agent_registry.agents)
        
        logger.info(
            "agent_status_updated",
            agent_id=agent_id,
            old_status=old_status.value,
            new_status=status.value,
            has_task=bool(current_task)
        )
        
        return True
    
    def assign_task(self, agent_id: str, task_description: str) -> bool:
        """
        Assign a task to an agent and set status to WORKING.
        
        Args:
            agent_id: Agent to assign task to
            task_description: Description of the task
            
        Returns:
            True if task assigned successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            logger.warning("agent_not_found", agent_id=agent_id)
            return False
        
        # Check if agent is available
        if agent.status not in [AgentStatus.IDLE, AgentStatus.WAITING]:
            logger.warning(
                "agent_not_available",
                agent_id=agent_id,
                status=agent.status.value
            )
            return False
        
        return self.update_status(
            agent_id,
            AgentStatus.WORKING,
            task_description
        )
    
    def complete_task(self, agent_id: str, success: bool = True) -> bool:
        """
        Mark agent's current task as completed.
        
        Args:
            agent_id: Agent that completed task
            success: Whether task completed successfully
            
        Returns:
            True if marked successfully
        """
        status = AgentStatus.COMPLETED if success else AgentStatus.FAILED
        
        result = self.update_status(agent_id, status)
        
        if result:
            # After completion, transition back to idle
            self.update_status(agent_id, AgentStatus.IDLE)
        
        return result
    
    def pause_agent(self, agent_id: str) -> bool:
        """
        Pause an agent's current work.
        
        Args:
            agent_id: Agent to pause
            
        Returns:
            True if paused successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            return False
        
        # Can only pause working agents
        if agent.status != AgentStatus.WORKING:
            logger.warning(
                "cannot_pause_non_working_agent",
                agent_id=agent_id,
                status=agent.status.value
            )
            return False
        
        return self.update_status(agent_id, AgentStatus.PAUSED)
    
    def resume_agent(self, agent_id: str) -> bool:
        """
        Resume a paused agent.
        
        Args:
            agent_id: Agent to resume
            
        Returns:
            True if resumed successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            return False
        
        # Can only resume paused agents
        if agent.status != AgentStatus.PAUSED:
            logger.warning(
                "cannot_resume_non_paused_agent",
                agent_id=agent_id,
                status=agent.status.value
            )
            return False
        
        return self.update_status(agent_id, AgentStatus.WORKING)
    
    def reset_agent(self, agent_id: str) -> bool:
        """
        Reset agent to idle state, clearing current task.
        
        Args:
            agent_id: Agent to reset
            
        Returns:
            True if reset successfully
        """
        return self.update_status(agent_id, AgentStatus.IDLE)


# Global lifecycle manager
agent_lifecycle = AgentLifecycle()