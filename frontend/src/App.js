/**
 * App Component (Orchestrator)
 * Thin coordination layer - delegates to specialized hooks and utils
 */

import React from 'react';
import './styles/themes/hacker-theme.css';

// Components
import Sidebar from './components/Layout/Sidebar';
import CodeTerminal from './components/Code/CodeTerminal';
import CodePanel from './components/Code/CodePanel';
import Header from './components/Header/Header';
import MessageList from './components/Chat/MessageList';
import ChatInput from './components/Chat/ChatInput';
import StatusMessages from './components/Common/StatusMessages';

// Hooks
import { useBackendHealth } from './hooks/useBackendHealth';
import { useModels } from './hooks/useModels';
import { useVoice } from './hooks/useVoice';
import { useChat } from './hooks/useChat';
import { useAppState } from './hooks/useAppState';
import { useAppEffects } from './hooks/useAppEffects';

// Utils
import { renderMessageContent } from './utils/messageRenderer';
import { 
  createVoiceMessageHandler, 
  createStreamCompletionHandler 
} from './utils/voiceCallbacks';

function App() {
  // === STATE MANAGEMENT ===
  const appState = useAppState();
  const { backendStatus } = useBackendHealth();
  const { models, selectedModel, setSelectedModel } = useModels();
  
  // === CHAT HOOK ===
  const { 
    messages, 
    input, 
    setInput, 
    loading, 
    sendMessage,
    currentCode,
    setCurrentCode,
    handleFileUpload,
    uploadedFile,
    clearUploadedFile
  } = useChat(selectedModel);
  
  // === VOICE HOOK ===
  const voiceMessageHandler = createVoiceMessageHandler(
    setInput, 
    (transcript) => sendMessage(transcript, streamCompletionHandler)
  );
  
  const { 
    isListening, 
    voiceEnabled, 
    inCallMode, 
    inCallModeRef,
    startVoiceInput, 
    startCallListening,
    toggleCallMode, 
    toggleVoice,
    speak
  } = useVoice(voiceMessageHandler);
  
  // === VOICE CALLBACKS ===
  const streamCompletionHandler = createStreamCompletionHandler({
    voiceEnabled,
    inCallModeRef,
    speak,
    startCallListening
  });
  
  // === SIDE EFFECTS ===
  useAppEffects({
    messages,
    loading,
    inCallMode,
    currentCode,
    scrollToBottom: appState.scrollToBottom,
    focusInput: appState.focusInput,
    openCodePanel: appState.openCodePanel
  });
  
  // === EVENT HANDLERS ===
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage(null, streamCompletionHandler);
    }
  };
  
  const handleSendClick = () => {
    sendMessage(null, streamCompletionHandler);
  };
  
  // === RENDER ===
  return (
    <div className={`app ${appState.codePanelOpen ? 'split-view' : ''}`}>
      
      {/* Sidebar */}
      <Sidebar 
        isOpen={appState.sidebarOpen} 
        toggleSidebar={appState.toggleSidebar} 
      />
      
      {/* Header */}
      <Header 
        toggleSidebar={appState.toggleSidebar}
        models={models}
        selectedModel={selectedModel}
        setSelectedModel={setSelectedModel}
        loading={loading}
        inCallMode={inCallMode}
        voiceEnabled={voiceEnabled}
        toggleVoice={toggleVoice}
        toggleCallMode={toggleCallMode}
        backendStatus={backendStatus}
        setCodeTerminalOpen={appState.openCodeTerminal}
      />
      
      {/* Main Chat Area */}
      <main className="main-container">
        
        {/* Messages */}
        <MessageList 
          messages={messages}
          loading={loading}
          messagesEndRef={appState.messagesEndRef}
          renderMessageContent={renderMessageContent}
        />
        
        {/* File Upload Indicator */}
        {uploadedFile && (
          <FileIndicator 
            file={uploadedFile}
            onRemove={clearUploadedFile}
          />
        )}
        
        {/* Chat Input */}
        <ChatInput 
          input={input}
          setInput={setInput}
          loading={loading}
          backendStatus={backendStatus}
          isListening={isListening}
          inCallMode={inCallMode}
          inputRef={appState.inputRef}
          handleKeyPress={handleKeyPress}
          handleSendClick={handleSendClick}
          startVoiceInput={startVoiceInput}
          onFileSelect={handleFileUpload}
        />
        
        {/* Status Messages */}
        <StatusMessages 
          inCallMode={inCallMode}
          backendStatus={backendStatus}
          isListening={isListening}
        />
      </main>
      
      {/* Code Terminal */}
      <CodeTerminal 
        isOpen={appState.codeTerminalOpen}
        onClose={appState.closeCodeTerminal}
      />
      
      {/* Code Panel */}
      {currentCode && (
        <CodePanel
          isOpen={appState.codePanelOpen}
          onClose={appState.closeCodePanel}
          code={currentCode.code}
          language={currentCode.language}
          title={currentCode.title}
        />
      )}
    </div>
  );
}

/**
 * File Upload Indicator Component
 * Extracted for clarity
 */
const FileIndicator = ({ file, onRemove }) => (
  <div className="file-indicator-container" style={{
    padding: '0 20px',
    marginBottom: '10px'
  }}>
    <div className="file-indicator" style={{
      background: 'linear-gradient(135deg, #1a1a2e 0%, #16213e 100%)',
      border: '2px solid #00ff00',
      padding: '12px 16px',
      borderRadius: '12px',
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      boxShadow: '0 4px 12px rgba(0, 255, 0, 0.2)',
      animation: 'slideIn 0.3s ease-out'
    }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
        <span style={{ 
          fontSize: '24px',
          animation: 'pulse 2s infinite'
        }}>📎</span>
        <div>
          <div style={{ 
            color: '#00ff00', 
            fontWeight: 'bold',
            fontSize: '14px',
            marginBottom: '2px'
          }}>
            {file.name}
          </div>
          <div style={{ 
            color: '#888', 
            fontSize: '12px'
          }}>
            {(file.size / 1024).toFixed(2)} KB • {file.type || 'text/plain'}
          </div>
        </div>
      </div>
      <button 
        onClick={onRemove}
        style={{
          background: '#ff4444',
          color: 'white',
          border: 'none',
          borderRadius: '8px',
          padding: '8px 12px',
          cursor: 'pointer',
          fontSize: '14px',
          fontWeight: 'bold',
          transition: 'all 0.2s',
          display: 'flex',
          alignItems: 'center',
          gap: '4px'
        }}
        onMouseEnter={(e) => {
          e.currentTarget.style.background = '#cc0000';
          e.currentTarget.style.transform = 'scale(1.05)';
        }}
        onMouseLeave={(e) => {
          e.currentTarget.style.background = '#ff4444';
          e.currentTarget.style.transform = 'scale(1)';
        }}
      >
        ✕ Remove
      </button>
    </div>
    
    {/* Animations */}
    <style>{`
      @keyframes slideIn {
        from {
          opacity: 0;
          transform: translateY(-10px);
        }
        to {
          opacity: 1;
          transform: translateY(0);
        }
      }

      @keyframes pulse {
        0%, 100% {
          transform: scale(1);
        }
        50% {
          transform: scale(1.1);
        }
      }
    `}</style>
  </div>
);

export default App;