import React from 'react';

function Header({
  toggleSidebar,
  models,
  selectedModel,
  setSelectedModel,
  loading,
  inCallMode,
  voiceEnabled,
  toggleVoice,
  toggleCallMode,
  backendStatus,
  setCodeTerminalOpen
}) {
  return (
    <header className="header">
      <button className="menu-btn" onClick={toggleSidebar}>☰</button>

      <div className="header-left">
        <h1 className="logo">J.A.R.V.I.S</h1>
        <span className="subtitle">Just A Rather Very Intelligent System</span>
      </div>

      <div className="header-right">

        {/* Model Selector */}
        <select 
          className="model-selector"
          value={selectedModel}
          onChange={(e) => setSelectedModel(e.target.value)}
          disabled={loading || inCallMode}
        >
          {models.length === 0 ? (
            <option>Loading models...</option>
          ) : (
            models.map((model, i) => (
              <option key={i} value={model}>{model}</option>
            ))
          )}
        </select>

        {/* 🔇 Voice Toggle */}
        <button 
          className="icon-btn" 
          onClick={toggleVoice}
          title={voiceEnabled ? "Voice Output: ON" : "Voice Output: OFF"}
          style={{ 
            opacity: voiceEnabled ? 1 : 0.5,
            color: voiceEnabled ? '#00ff00' : '#666'
          }}
        >
          {voiceEnabled ? '🔊' : '🔇'}
        </button>

        {/* 📞 CALL BUTTON */}
        <button 
          className="icon-btn call-btn" 
          onClick={toggleCallMode}
          title={inCallMode ? "End Call" : "Start Voice Call"}
          disabled={backendStatus !== 'online'}
          style={{
            background: inCallMode ? '#ff0000' : 'transparent',
            color: inCallMode ? '#ffffff' : '#00ff00',
            border: inCallMode ? '2px solid #ff0000' : '2px solid #00ff00',
            animation: inCallMode ? 'pulse 1.5s infinite' : 'none',
            boxShadow: inCallMode ? '0 0 20px #ff0000' : 'none'
          }}
        >
          {inCallMode ? '📞' : '📞'}
        </button>

        {/* Video Call (placeholder) */}
        <button 
          className="icon-btn" 
          title="Video Call (Coming Soon)"
          disabled
          style={{ opacity: 0.5 }}
        >
          🎥
        </button>

        {/* Code Executor Button */}
        <button 
          onClick={() => setCodeTerminalOpen(prev => !prev)}
          className="code-terminal-btn icon-btn"
          title="Open Code Executor"
          style={{ marginLeft: '8px' }}
        >
          💻
        </button>

        {/* Status */}
        <div className={`status-indicator ${backendStatus}`}>
          <span className="status-dot"></span>
          <span className="status-text">{backendStatus}</span>
        </div>

      </div>
    </header>
  );
}

export default Header;