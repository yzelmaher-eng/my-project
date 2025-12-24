import api from './api';

export const chatService = {
  // Send a chat message with reasoning support
  sendMessage: async (
    message, 
    model, 
    conversationId = 'default', 
    useRag = true,
    enableReasoning = true  // 🆕 NEW: Enable reasoning by default
  ) => {
    const response = await api.post('/api/chat', {
      message,
      model,
      prompt_style: 'default',
      conversation_id: conversationId,
      use_rag: useRag,
      enable_reasoning: enableReasoning  // 🆕 NEW: Send to backend
    });
    return response.data;
  },

  // Get chat history (for future use)
  getChatHistory: async (conversationId = 'default') => {
    const response = await api.get(`/api/chat/history/${conversationId}`);
    return response.data;
  },

  // Clear chat history (for future use)
  clearChatHistory: async (conversationId = 'default') => {
    const response = await api.delete(`/api/chat/history/${conversationId}`);
    return response.data;
  }
};