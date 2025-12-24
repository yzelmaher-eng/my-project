import { useState, useEffect } from 'react';
import { healthService } from '../services/healthService';

export const useBackendHealth = () => {
  const [backendStatus, setBackendStatus] = useState('checking');

  const checkHealth = async () => {
    try {
      const data = await healthService.checkHealth();
      setBackendStatus(data.status === 'healthy' ? 'online' : 'offline');
    } catch (err) {
      setBackendStatus('offline');
    }
  };

  // Check health on mount and every 10 seconds
  useEffect(() => {
    checkHealth();
    const interval = setInterval(checkHealth, 10000);
    return () => clearInterval(interval);
  }, []);

  return {
    backendStatus,
    checkHealth
  };
};