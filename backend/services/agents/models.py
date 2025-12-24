"""
Agent Models
Defines agent data structures and types
"""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional
import uuid


class AgentStatus(Enum):
    """Agent status states"""
    IDLE = "idle"
    WORKING = "working"
    WAITING = "waiting"
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"


class AgentType(Enum):
    """Types of agents available"""
    JARVIS = "jarvis"           # Main conversational agent
    PLANNER = "planner"         # Plans tasks and breaks down goals
    BUILDER = "builder"         # Builds/writes code
    REVIEWER = "reviewer"       # Reviews code and provides feedback
    FIXER = "fixer"             # Fixes bugs and errors
    TESTER = "tester"           # Tests code and validates
    RESEARCHER = "researcher"   # Researches information
    DOCUMENTER = "documenter"   # Creates documentation


class Agent:
    """Represents a single agent"""
    
    # Default system prompts by agent type
    DEFAULT_PROMPTS = {
        AgentType.JARVIS: "You are JARVIS, the main AI assistant coordinating all other agents.",
        AgentType.PLANNER: "You are a strategic planner. Break down complex goals into actionable tasks.",
        AgentType.BUILDER: "You are a code builder. Write clean, efficient, well-documented code.",
        AgentType.REVIEWER: "You are a code reviewer. Provide constructive feedback and identify issues.",
        AgentType.FIXER: "You are a bug fixer. Diagnose and fix code issues efficiently.",
        AgentType.TESTER: "You are a code tester. Write tests and validate functionality.",
        AgentType.RESEARCHER: "You are a researcher. Gather and synthesize information on topics.",
        AgentType.DOCUMENTER: "You are a documentation specialist. Create clear, comprehensive docs."
    }
    
    def __init__(
        self,
        agent_type: AgentType,
        agent_id: Optional[str] = None,
        model: str = "llama3.1:latest",
        system_prompt: Optional[str] = None
    ):
        self.agent_id = agent_id or str(uuid.uuid4())
        self.agent_type = agent_type
        self.model = model
        self.status = AgentStatus.IDLE
        self.current_task = None
        self.created_at = datetime.now().isoformat()
        self.last_activity = datetime.now().isoformat()
        self.system_prompt = system_prompt or self._get_default_prompt()
        self.memory: List[Dict] = []
        self.tools: List[str] = []
        self.metrics = {
            "tasks_completed": 0,
            "tasks_failed": 0,
            "total_tokens": 0,
            "avg_response_time": 0.0
        }
    
    def _get_default_prompt(self) -> str:
        """Get default system prompt based on agent type"""
        return self.DEFAULT_PROMPTS.get(
            self.agent_type,
            "You are a helpful AI agent."
        )
    
    def to_dict(self) -> Dict:
        """Convert agent to dictionary"""
        return {
            "agent_id": self.agent_id,
            "agent_type": self.agent_type.value,
            "model": self.model,
            "status": self.status.value,
            "current_task": self.current_task,
            "created_at": self.created_at,
            "last_activity": self.last_activity,
            "memory_size": len(self.memory),
            "tools": self.tools,
            "metrics": self.metrics,
            "system_prompt": self.system_prompt
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Agent':
        """Create agent from dictionary"""
        agent = cls(
            agent_type=AgentType(data['agent_type']),
            agent_id=data['agent_id'],
            model=data['model'],
            system_prompt=data.get('system_prompt')
        )
        
        agent.status = AgentStatus(data['status'])
        agent.current_task = data.get('current_task')
        agent.created_at = data['created_at']
        agent.last_activity = data['last_activity']
        agent.memory = data.get('memory', [])
        agent.tools = data.get('tools', [])
        agent.metrics = data.get('metrics', agent.metrics)
        
        return agent