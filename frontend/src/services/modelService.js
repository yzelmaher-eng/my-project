import api from './api';

export const modelService = {
  // Fetch available models
  getModels: async () => {
    const response = await api.get('/api/models');
    return response.data;
  },

  // Get model info (for future use)
  getModelInfo: async (modelName) => {
    const response = await api.get(`/api/models/${modelName}`);
    return response.data;
  }
};