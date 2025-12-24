import api from './api';

export const agentService = {
  // Get all agents
  getAllAgents: async () => {
    const response = await api.get('/api/agents');
    return response.data;
  },

  // Get specific agent
  getAgent: async (agentId) => {
    const response = await api.get(`/api/agents/${agentId}`);
    return response.data;
  },

  // Create new agent
  createAgent: async (agentType, model = 'llama3.1:latest', systemPrompt = null, tools = null) => {
    const response = await api.post('/api/agents/create', {
      agent_type: agentType,
      model,
      system_prompt: systemPrompt,
      tools
    });
    return response.data;
  },

  // Delete agent
  deleteAgent: async (agentId) => {
    const response = await api.delete(`/api/agents/${agentId}`);
    return response.data;
  },

  // Update agent status
  updateAgentStatus: async (agentId, status, currentTask = null) => {
    const response = await api.put(`/api/agents/${agentId}/status`, {
      status,
      current_task: currentTask
    });
    return response.data;
  },

  // Add to agent memory
  addToAgentMemory: async (agentId, role, content, metadata = null) => {
    const response = await api.post(`/api/agents/${agentId}/memory`, {
      role,
      content,
      metadata
    });
    return response.data;
  },

  // Get agent memory
  getAgentMemory: async (agentId, lastN = 10) => {
    const response = await api.get(`/api/agents/${agentId}/memory`, {
      params: { last_n: lastN }
    });
    return response.data;
  },

  // Clear agent memory
  clearAgentMemory: async (agentId) => {
    const response = await api.delete(`/api/agents/${agentId}/memory`);
    return response.data;
  },

  // Update agent metrics
  updateAgentMetrics: async (agentId, taskCompleted, tokensUsed, responseTime) => {
    const response = await api.put(`/api/agents/${agentId}/metrics`, {
      task_completed: taskCompleted,
      tokens_used: tokensUsed,
      response_time: responseTime
    });
    return response.data;
  },

  // Get agents by type
  getAgentsByType: async (agentType) => {
    const response = await api.get(`/api/agents/type/${agentType}`);
    return response.data;
  },

  // Get working agents
  getWorkingAgents: async () => {
    const response = await api.get('/api/agents/status/working');
    return response.data;
  },

  // Get available agents
  getAvailableAgents: async () => {
    const response = await api.get('/api/agents/status/available');
    return response.data;
  },

  // Get JARVIS agent
  getJarvis: async () => {
    const response = await api.get('/api/agents/jarvis');
    return response.data;
  }
};