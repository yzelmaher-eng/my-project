import React, { useRef } from 'react';

function ChatInput({ 
  input, 
  setInput, 
  loading, 
  backendStatus, 
  isListening, 
  inCallMode,
  inputRef,
  handleKeyPress,
  handleSendClick,
  startVoiceInput,
  onFileSelect  // 🆕 NEW: File selection callback
}) {
  const fileInputRef = useRef(null);

  // 🆕 Handle file button click
  const handleFileButtonClick = () => {
    fileInputRef.current?.click();
  };

  // 🆕 Handle file selection
  const handleFileChange = (e) => {
    const file = e.target.files?.[0];
    if (file && onFileSelect) {
      onFileSelect(file);
    }
    // Reset input so same file can be selected again
    e.target.value = '';
  };

  return (
    <div className="input-container">
      {/* 🎤 MICROPHONE BUTTON */}
      <button
        className="mic-button"
        onClick={startVoiceInput}
        disabled={loading || backendStatus !== 'online' || isListening || inCallMode}
        title="Click to speak once"
        style={{
          background: isListening ? '#ff0000' : '#00ff00',
          animation: isListening ? 'pulse 1s infinite' : 'none',
          opacity: inCallMode ? 0.3 : 1,
          cursor: inCallMode ? 'not-allowed' : 'pointer'
        }}
      >
        {isListening ? '🎤' : '🎙️'}
      </button>

      {/* 📎 FILE UPLOAD BUTTON (NEW) */}
      <button
        className="file-button"
        onClick={handleFileButtonClick}
        disabled={loading || backendStatus !== 'online' || inCallMode}
        title="Upload file (.txt, .py, .js, etc.)"
        style={{
          background: '#0088ff',
          color: 'white',
          border: 'none',
          borderRadius: '8px',
          width: '45px',
          height: '45px',
          cursor: loading || backendStatus !== 'online' || inCallMode ? 'not-allowed' : 'pointer',
          fontSize: '20px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          marginLeft: '8px',
          opacity: (loading || backendStatus !== 'online' || inCallMode) ? 0.3 : 1,
          transition: 'all 0.2s'
        }}
        onMouseEnter={(e) => {
          if (!loading && backendStatus === 'online' && !inCallMode) {
            e.currentTarget.style.background = '#0066cc';
            e.currentTarget.style.transform = 'scale(1.05)';
          }
        }}
        onMouseLeave={(e) => {
          e.currentTarget.style.background = '#0088ff';
          e.currentTarget.style.transform = 'scale(1)';
        }}
      >
        📎
      </button>

      {/* Hidden file input */}
      <input
        ref={fileInputRef}
        type="file"
        accept=".txt,.py,.js,.jsx,.ts,.tsx,.json,.md,.csv,.html,.css,.xml,.yml,.yaml,.sh,.bat,.sql,.c,.cpp,.java,.go,.rs,.php,.rb,.swift,.kt"
        onChange={handleFileChange}
        style={{ display: 'none' }}
      />

      <textarea
        ref={inputRef}
        className="input-box"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onKeyPress={handleKeyPress}
        placeholder={
          inCallMode 
            ? "📞 In call mode - Just speak!"
            : isListening 
              ? "🎤 Listening..." 
              : backendStatus === 'offline' 
                ? "Backend offline..." 
                : "Type message, 📎 upload file, or 🎙️ to speak..."
        }
        disabled={loading || backendStatus !== 'online' || isListening || inCallMode}
        rows={1}
        style={{
          resize: 'none',
          overflowY: 'auto',
          minHeight: '50px',
          maxHeight: '150px',
          opacity: inCallMode ? 0.5 : 1,
          marginLeft: '8px'
        }}
      />
      
      <button 
        className="send-button"
        onClick={handleSendClick}
        disabled={loading || !input.trim() || backendStatus !== 'online' || inCallMode}
        style={{
          opacity: inCallMode ? 0.3 : 1
        }}
      >
        {loading ? "⏳" : "▶"}
      </button>
    </div>
  );
}

export default ChatInput;