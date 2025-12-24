"""
API endpoints for Agent Management
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from services.agents.manager import AgentType, AgentStatus

router = APIRouter()

class CreateAgentRequest(BaseModel):
    agent_type: str
    model: str = "llama3.1:latest"
    system_prompt: Optional[str] = None
    tools: Optional[List[str]] = None

class UpdateAgentStatusRequest(BaseModel):
    status: str
    current_task: Optional[str] = None

class AddMemoryRequest(BaseModel):
    role: str
    content: str
    metadata: Optional[dict] = None

class UpdateMetricsRequest(BaseModel):
    task_completed: bool = False
    tokens_used: int = 0
    response_time: float = 0.0

@router.get('/api/agents')
async def list_agents():
    """Get all agents summary"""
    from config import agent_manager
    return agent_manager.get_all_agents_summary()

@router.get('/api/agents/{agent_id}')
async def get_agent(agent_id: str):
    """Get specific agent details"""
    from config import agent_manager
    agent = agent_manager.get_agent(agent_id)
    
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    return agent.to_dict()

@router.post('/api/agents/create')
async def create_agent(request: CreateAgentRequest):
    """Create a new agent"""
    from config import agent_manager
    
    try:
        agent_type = AgentType(request.agent_type)
    except ValueError:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid agent type. Must be one of: {[t.value for t in AgentType]}"
        )
    
    agent = agent_manager.create_agent(
        agent_type=agent_type,
        model=request.model,
        system_prompt=request.system_prompt,
        tools=request.tools
    )
    
    return {
        "success": True,
        "agent": agent.to_dict(),
        "message": f"Created {agent_type.value} agent"
    }

@router.delete('/api/agents/{agent_id}')
async def delete_agent(agent_id: str):
    """Delete an agent"""
    from config import agent_manager
    
    success = agent_manager.delete_agent(agent_id)
    
    if not success:
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete agent (might be JARVIS or not found)"
        )
    
    return {
        "success": True,
        "message": f"Deleted agent {agent_id}"
    }

@router.put('/api/agents/{agent_id}/status')
async def update_agent_status(agent_id: str, request: UpdateAgentStatusRequest):
    """Update agent status"""
    from config import agent_manager
    
    agent = agent_manager.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    try:
        status = AgentStatus(request.status)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status. Must be one of: {[s.value for s in AgentStatus]}"
        )
    
    agent_manager.update_agent_status(agent_id, status, request.current_task)
    
    return {
        "success": True,
        "agent": agent.to_dict()
    }

@router.post('/api/agents/{agent_id}/memory')
async def add_to_memory(agent_id: str, request: AddMemoryRequest):
    """Add message to agent's memory"""
    from config import agent_manager
    
    agent = agent_manager.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    agent_manager.add_to_agent_memory(
        agent_id,
        request.role,
        request.content,
        request.metadata
    )
    
    return {
        "success": True,
        "message": "Added to agent memory"
    }

@router.get('/api/agents/{agent_id}/memory')
async def get_agent_memory(agent_id: str, last_n: int = 10):
    """Get agent's recent memory"""
    from config import agent_manager
    
    agent = agent_manager.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    memory = agent_manager.get_agent_memory(agent_id, last_n)
    
    return {
        "agent_id": agent_id,
        "memory": memory,
        "total_entries": len(agent.memory)
    }

@router.delete('/api/agents/{agent_id}/memory')
async def clear_agent_memory(agent_id: str):
    """Clear agent's memory"""
    from config import agent_manager
    
    agent = agent_manager.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    agent_manager.clear_agent_memory(agent_id)
    
    return {
        "success": True,
        "message": "Cleared agent memory"
    }

@router.put('/api/agents/{agent_id}/metrics')
async def update_metrics(agent_id: str, request: UpdateMetricsRequest):
    """Update agent metrics"""
    from config import agent_manager
    
    agent = agent_manager.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    agent_manager.update_agent_metrics(
        agent_id,
        request.task_completed,
        request.tokens_used,
        request.response_time
    )
    
    return {
        "success": True,
        "metrics": agent.metrics
    }

@router.get('/api/agents/type/{agent_type}')
async def get_agents_by_type(agent_type: str):
    """Get all agents of a specific type"""
    from config import agent_manager
    
    try:
        agent_type_enum = AgentType(agent_type)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid agent type. Must be one of: {[t.value for t in AgentType]}"
        )
    
    agents = agent_manager.get_agents_by_type(agent_type_enum)
    
    return {
        "agent_type": agent_type,
        "count": len(agents),
        "agents": [agent.to_dict() for agent in agents]
    }

@router.get('/api/agents/status/working')
async def get_working_agents():
    """Get all agents currently working"""
    from config import agent_manager
    
    agents = agent_manager.get_working_agents()
    
    return {
        "count": len(agents),
        "agents": [agent.to_dict() for agent in agents]
    }

@router.get('/api/agents/status/available')
async def get_available_agents():
    """Get all available (idle/waiting) agents"""
    from config import agent_manager
    
    agents = agent_manager.get_available_agents()
    
    return {
        "count": len(agents),
        "agents": [agent.to_dict() for agent in agents]
    }

@router.get('/api/agents/jarvis')
async def get_jarvis():
    """Get JARVIS agent"""
    from config import agent_manager
    
    jarvis = agent_manager.get_jarvis()
    
    if not jarvis:
        raise HTTPException(status_code=404, detail="JARVIS agent not found")
    
    return jarvis.to_dict()