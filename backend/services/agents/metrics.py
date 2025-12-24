"""
Agent Metrics
Tracks agent performance and statistics
"""

import structlog
from services.agents.registry import agent_registry
from services.agents.storage import agent_storage

logger = structlog.get_logger()


class AgentMetrics:
    """
    Manages agent performance metrics and statistics.
    Tracks tasks, tokens, and response times.
    """
    
    def record_task_completion(
        self,
        agent_id: str,
        success: bool = True,
        tokens_used: int = 0,
        response_time: float = 0.0
    ) -> bool:
        """
        Record task completion and update metrics.
        
        Args:
            agent_id: Agent that completed task
            success: Whether task succeeded
            tokens_used: Number of tokens consumed
            response_time: Time taken in seconds
            
        Returns:
            True if metrics updated successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            logger.warning("agent_not_found", agent_id=agent_id)
            return False
        
        # Update task counts
        if success:
            agent.metrics["tasks_completed"] += 1
        else:
            agent.metrics["tasks_failed"] += 1
        
        # Update token count
        agent.metrics["total_tokens"] += tokens_used
        
        # Update average response time
        self._update_average_response_time(agent, response_time)
        
        agent_storage.save_agents(agent_registry.agents)
        
        logger.info(
            "metrics_updated",
            agent_id=agent_id,
            success=success,
            tokens=tokens_used,
            response_time=response_time
        )
        
        return True
    
    def _update_average_response_time(self, agent, new_time: float):
        """
        Update running average of response time.
        
        Args:
            agent: Agent instance
            new_time: Latest response time
        """
        total_tasks = (
            agent.metrics["tasks_completed"] +
            agent.metrics["tasks_failed"]
        )
        
        if total_tasks == 0:
            agent.metrics["avg_response_time"] = 0.0
            return
        
        current_avg = agent.metrics["avg_response_time"]
        
        # Calculate new average: (old_avg * (n-1) + new_value) / n
        new_avg = (current_avg * (total_tasks - 1) + new_time) / total_tasks
        agent.metrics["avg_response_time"] = round(new_avg, 3)
    
    def get_metrics(self, agent_id: str) -> dict:
        """
        Get agent's current metrics.
        
        Args:
            agent_id: Agent to get metrics for
            
        Returns:
            Metrics dict or empty dict if agent not found
        """
        agent = agent_registry.get_agent(agent_id)
        return agent.metrics.copy() if agent else {}
    
    def reset_metrics(self, agent_id: str) -> bool:
        """
        Reset agent's metrics to zero.
        
        Args:
            agent_id: Agent to reset
            
        Returns:
            True if reset successfully
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            logger.warning("agent_not_found", agent_id=agent_id)
            return False
        
        agent.metrics = {
            "tasks_completed": 0,
            "tasks_failed": 0,
            "total_tokens": 0,
            "avg_response_time": 0.0
        }
        
        agent_storage.save_agents(agent_registry.agents)
        
        logger.info("metrics_reset", agent_id=agent_id)
        return True
    
    def get_success_rate(self, agent_id: str) -> float:
        """
        Calculate agent's task success rate.
        
        Args:
            agent_id: Agent to calculate for
            
        Returns:
            Success rate as percentage (0-100)
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            return 0.0
        
        total = (
            agent.metrics["tasks_completed"] +
            agent.metrics["tasks_failed"]
        )
        
        if total == 0:
            return 0.0
        
        return round(
            (agent.metrics["tasks_completed"] / total) * 100,
            2
        )
    
    def get_total_tasks(self, agent_id: str) -> int:
        """
        Get total number of tasks (completed + failed).
        
        Args:
            agent_id: Agent to check
            
        Returns:
            Total task count
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            return 0
        
        return (
            agent.metrics["tasks_completed"] +
            agent.metrics["tasks_failed"]
        )
    
    def get_performance_summary(self, agent_id: str) -> dict:
        """
        Get comprehensive performance summary.
        
        Args:
            agent_id: Agent to analyze
            
        Returns:
            Dict with performance statistics
        """
        agent = agent_registry.get_agent(agent_id)
        
        if not agent:
            return {}
        
        return {
            "agent_id": agent_id,
            "agent_type": agent.agent_type.value,
            "tasks_completed": agent.metrics["tasks_completed"],
            "tasks_failed": agent.metrics["tasks_failed"],
            "total_tasks": self.get_total_tasks(agent_id),
            "success_rate": self.get_success_rate(agent_id),
            "total_tokens": agent.metrics["total_tokens"],
            "avg_response_time": agent.metrics["avg_response_time"],
            "status": agent.status.value
        }


# Global metrics manager
agent_metrics = AgentMetrics()