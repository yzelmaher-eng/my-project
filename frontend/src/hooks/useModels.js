import { useState, useEffect } from 'react';
import { modelService } from '../services/modelService';

export const useModels = () => {
  const [models, setModels] = useState([]);
  const [selectedModel, setSelectedModel] = useState("llama3.1:latest");

  const fetchModels = async () => {
    try {
      const data = await modelService.getModels();
      
      if (data.models && data.models.length > 0) {
        setModels(data.models);

        // Try to find and select llama3.1
        const llama31 = data.models.find(m => m.includes("llama3.1"));
        if (llama31) {
          setSelectedModel(llama31);
        } else {
          setSelectedModel(data.models[0]);
        }
      }
    } catch (err) {
      console.error("Failed to fetch models:", err);
    }
  };

  // Fetch models on mount
  useEffect(() => {
    fetchModels();
  }, []);

  return {
    models,
    selectedModel,
    setSelectedModel,
    fetchModels
  };
};