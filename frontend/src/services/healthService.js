import api from './api';

export const healthService = {
  // Check backend health status
  checkHealth: async () => {
    const response = await api.get('/api/health');
    return response.data;
  },

  // Get system info (for future use)
  getSystemInfo: async () => {
    const response = await api.get('/api/system/info');
    return response.data;
  }
};