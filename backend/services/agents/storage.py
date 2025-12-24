"""
Agent Storage
Handles persistence of agents to/from JSON
"""

import json
import os
from datetime import datetime
from typing import Dict, List
import structlog
from services.agents.models import Agent

logger = structlog.get_logger()


class AgentStorage:
    """
    Manages agent persistence to disk.
    Handles JSON serialization and file I/O.
    """
    
    def __init__(self, agents_file: str = "data/agents.json"):
        self.agents_file = agents_file
        self._ensure_directory()
    
    def _ensure_directory(self):
        """Create data directory if it doesn't exist"""
        directory = os.path.dirname(self.agents_file)
        if directory:
            os.makedirs(directory, exist_ok=True)
    
    def load_agents(self) -> Dict[str, Agent]:
        """
        Load agents from file.
        
        Returns:
            Dict mapping agent_id to Agent objects
        """
        agents = {}
        
        if not os.path.exists(self.agents_file):
            logger.info("agents_file_not_found", file=self.agents_file)
            return agents
        
        try:
            with open(self.agents_file, 'r') as f:
                data = json.load(f)
            
            for agent_data in data.get('agents', []):
                agent = Agent.from_dict(agent_data)
                agents[agent.agent_id] = agent
            
            logger.info(
                "agents_loaded",
                count=len(agents),
                file=self.agents_file
            )
            
        except json.JSONDecodeError as e:
            logger.error(
                "agents_json_error",
                error=str(e),
                file=self.agents_file
            )
        except Exception as e:
            logger.error(
                "agents_load_error",
                error=str(e),
                file=self.agents_file
            )
        
        return agents
    
    def save_agents(self, agents: Dict[str, Agent]):
        """
        Save agents to file.
        
        Args:
            agents: Dict mapping agent_id to Agent objects
        """
        try:
            data = {
                "agents": [agent.to_dict() for agent in agents.values()],
                "last_updated": datetime.now().isoformat()
            }
            
            with open(self.agents_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            logger.debug(
                "agents_saved",
                count=len(agents),
                file=self.agents_file
            )
            
        except Exception as e:
            logger.error(
                "agents_save_error",
                error=str(e),
                file=self.agents_file
            )
    
    def backup_agents(self):
        """Create backup of current agents file"""
        if os.path.exists(self.agents_file):
            backup_file = f"{self.agents_file}.backup"
            try:
                with open(self.agents_file, 'r') as src:
                    with open(backup_file, 'w') as dst:
                        dst.write(src.read())
                logger.info("agents_backed_up", backup=backup_file)
            except Exception as e:
                logger.error("agents_backup_error", error=str(e))


# Global storage instance
agent_storage = AgentStorage()