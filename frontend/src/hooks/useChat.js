import { useState, useRef, useEffect, useCallback } from 'react';
import { chatService } from '../services/chatService';

// ✅ Extract code blocks from markdown
const extractCodeBlocks = (text) => {
  const codeBlockRegex = /```(\w+)?\n([\s\S]*?)```/g;
  const codeBlocks = [];
  let match;
  
  while ((match = codeBlockRegex.exec(text)) !== null) {
    codeBlocks.push({
      language: match[1] || 'text',
      code: match[2].trim(),
      fullMatch: match[0]
    });
  }
  
  return codeBlocks;
};

// ✅ Remove code blocks but keep text
const removeCodeBlocks = (text) => {
  return text.replace(/```(\w+)?\n[\s\S]*?```/g, '').trim();
};

export const useChat = (selectedModel) => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  
  // ✅ Code block state
  const [currentCode, setCurrentCode] = useState(null);
  
  // 🆕 Terminal output state - agent can read this!
  const [lastTerminalOutput, setLastTerminalOutput] = useState(null);
  
  // 🆕 File upload state
  const [uploadedFile, setUploadedFile] = useState(null);
  
  const streamingRef = useRef(false);
  const streamTimeoutRef = useRef(null);
  const fullTextRef = useRef('');

  // 🆕 Stream text character by character
  const streamText = (fullText, messageIndex, isMemoryCommand, reasoning, hasReasoning, onStreamComplete) => {
    streamingRef.current = true;
    fullTextRef.current = fullText;
    
    // ✅ Extract code blocks immediately from full text
    const codeBlocks = extractCodeBlocks(fullText);
    
    // ✅ If code exists, send to code panel immediately
    if (codeBlocks.length > 0) {
      const primaryCode = codeBlocks[0]; // Use first code block
      setCurrentCode({
        code: primaryCode.code,
        language: primaryCode.language,
        title: `Code from Jarvis (${primaryCode.language})`
      });
    }
    
    // ✅ Remove code blocks from display text
    const textOnly = removeCodeBlocks(fullText);
    
    let currentIndex = 0;
    const streamSpeed = 20;

    const streamNextChunk = () => {
      if (!streamingRef.current) return;

      if (currentIndex < textOnly.length) {
        const chunkSize = Math.floor(Math.random() * 3) + 1;
        const nextChunk = textOnly.slice(0, currentIndex + chunkSize);
        
        setMessages(prev => {
          const newMessages = [...prev];
          if (newMessages[messageIndex]) {
            newMessages[messageIndex] = {
              ...newMessages[messageIndex],
              content: nextChunk,
              fullContent: textOnly,
              hasCode: codeBlocks.length > 0,
              reasoning: reasoning,
              has_reasoning: hasReasoning
            };
          }
          return newMessages;
        });

        currentIndex += chunkSize;
        streamTimeoutRef.current = setTimeout(streamNextChunk, streamSpeed);
      } else {
        streamingRef.current = false;
        setLoading(false);

        setMessages(prev => {
          const newMessages = [...prev];
          if (newMessages[messageIndex]) {
            newMessages[messageIndex] = {
              ...newMessages[messageIndex],
              isStreaming: false,
              fullContent: textOnly
            };
          }
          return newMessages;
        });

        if (onStreamComplete) {
          onStreamComplete(fullText, isMemoryCommand);
        }
      }
    };

    streamNextChunk();
  };

  // 🆕 READ FILE CONTENT
  const readFileContent = async (file) => {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onload = (e) => resolve(e.target.result);
      reader.onerror = (e) => reject(e);
      reader.readAsText(file);
    });
  };

  // 🆕 HANDLE FILE UPLOAD
  const handleFileUpload = useCallback(async (file) => {
    try {
      console.log('[CHAT] File selected:', file.name, file.type, file.size);
      
      // Check file size (max 5MB)
      if (file.size > 5 * 1024 * 1024) {
        throw new Error('File too large (max 5MB)');
      }

      // Read file content
      const content = await readFileContent(file);
      
      setUploadedFile({
        name: file.name,
        type: file.type,
        size: file.size,
        content: content
      });

      // Auto-populate input with file reference
      setInput(prev => {
        const filePrompt = `📎 Uploaded file: ${file.name}\n\nPlease analyze this file.`;
        return prev ? `${prev}\n\n${filePrompt}` : filePrompt;
      });

      console.log('[CHAT] File uploaded successfully:', file.name);
    } catch (error) {
      console.error('[CHAT] File upload error:', error);
      alert(`Failed to upload file: ${error.message}`);
    }
  }, []);

  // 📤 SEND MESSAGE (ENHANCED WITH FILE SUPPORT)
  const sendMessage = async (messageText = null, onStreamComplete) => {
    const textToSend = messageText || input.trim();
    if (!textToSend) return;

    setInput('');
    setLoading(true);

    // 🆕 Build message with file content and terminal context
    let messageWithContext = textToSend;
    
    // Add uploaded file content
    if (uploadedFile) {
      messageWithContext = `${textToSend}

<uploaded_file>
Filename: ${uploadedFile.name}
Type: ${uploadedFile.type || 'text/plain'}
Size: ${(uploadedFile.size / 1024).toFixed(2)} KB

Content:
${uploadedFile.content}
</uploaded_file>`;
      
      console.log('[CHAT] Sending message with file:', uploadedFile.name);
    }
    
    // Add terminal context if available
    if (lastTerminalOutput) {
      messageWithContext += `

<terminal_output>
${lastTerminalOutput.success ? '✅ Execution successful:' : '❌ Execution failed:'}
${lastTerminalOutput.output || lastTerminalOutput.error}
</terminal_output>`;
      
      console.log('[CHAT] Sending message with terminal context');
    }

    // Show user message with file indicator
    const displayMessage = uploadedFile 
      ? `${textToSend}\n\n📎 ${uploadedFile.name} (${(uploadedFile.size / 1024).toFixed(2)} KB)`
      : textToSend;

    setMessages(prev => [...prev, { 
      role: 'user', 
      content: displayMessage,
      timestamp: new Date().toLocaleTimeString(),
      hasFile: !!uploadedFile,
      hasTerminalContext: !!lastTerminalOutput
    }]);

    try {
      const data = await chatService.sendMessage(
        messageWithContext,
        selectedModel,
        'default',
        true,
        true
      );
      
      setMessages(prev => {
        const messageIndex = prev.length;
        
        const newMessages = [...prev, {
          role: 'assistant', 
          content: '',
          fullContent: data.response,
          timestamp: new Date().toLocaleTimeString(),
          rag_used: data.rag_used,
          rag_sources: data.rag_sources,
          isStreaming: true,
          reasoning: data.reasoning,
          has_reasoning: data.has_reasoning
        }];

        setTimeout(() => {
          streamText(
            data.response, 
            messageIndex, 
            data.is_memory_command,
            data.reasoning,
            data.has_reasoning,
            onStreamComplete
          );
        }, 0);

        return newMessages;
      });

      // 🆕 Clear file and terminal output after sending
      setUploadedFile(null);
      setLastTerminalOutput(null);

    } catch (error) {
      console.error('Chat error:', error);
      
      setMessages(prev => [...prev, { 
        role: 'error', 
        content: `❌ Error: ${error.message}`,
        timestamp: new Date().toLocaleTimeString()
      }]);
      setLoading(false);
      
      // Clear states on error too
      setUploadedFile(null);
    }
  };

  // 🆕 Function to set terminal output (call this after code execution)
  const setTerminalOutput = useCallback((executionResult) => {
    console.log('[CHAT] Terminal output captured:', executionResult);
    setLastTerminalOutput(executionResult);
  }, []);

  // 🆕 Clear uploaded file
  const clearUploadedFile = useCallback(() => {
    setUploadedFile(null);
  }, []);

  useEffect(() => {
    return () => {
      streamingRef.current = false;
      if (streamTimeoutRef.current) {
        clearTimeout(streamTimeoutRef.current);
      }
    };
  }, []);

  return {
    messages,
    input,
    setInput,
    loading,
    sendMessage,
    currentCode,
    setCurrentCode,
    setTerminalOutput,
    lastTerminalOutput,
    hasTerminalContext: !!lastTerminalOutput,
    handleFileUpload,        // 🆕 NEW
    uploadedFile,            // 🆕 NEW
    clearUploadedFile        // 🆕 NEW
  };
};