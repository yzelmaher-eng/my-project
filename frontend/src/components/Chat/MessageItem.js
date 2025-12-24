import React, { useState } from 'react';

function MessageItem({ message, renderMessageContent }) {
  const [reasoningExpanded, setReasoningExpanded] = useState(false);

  return (
    <div className={`message ${message.role}`}>
      <div className="message-header">
        <span className="message-sender">
          {message.role === 'user' ? '👤 YOU' : message.role === 'error' ? '⚠ SYSTEM' : '🤖 JARVIS'}
        </span>
        <span className="message-time">
          {message.timestamp}
          {message.rag_used && (
            <span style={{marginLeft: '10px', fontSize: '0.8em', opacity: 0.7}}>
              🧠 RAG ({message.rag_sources} sources)
            </span>
          )}
          {message.isStreaming && (
            <span style={{marginLeft: '10px', fontSize: '0.8em', color: '#00ff00'}}>
              ⚡ Typing...
            </span>
          )}
          {message.hasCode && !message.isStreaming && (
            <span style={{marginLeft: '10px', fontSize: '0.8em', color: '#00aaff'}}>
              💻 Code in panel
            </span>
          )}
          {/* 🆕 NEW: Reasoning indicator */}
          {message.has_reasoning && !message.isStreaming && (
            <span style={{marginLeft: '10px', fontSize: '0.8em', color: '#ff00ff'}}>
              🧠 Reasoning
            </span>
          )}
        </span>
      </div>

      {/* 🆕 NEW: Reasoning Section (Collapsible) */}
      {message.has_reasoning && message.reasoning && (
        <div className="reasoning-section">
          <div 
            className="reasoning-toggle"
            onClick={() => setReasoningExpanded(!reasoningExpanded)}
          >
            <span className="reasoning-icon">
              {reasoningExpanded ? '▼' : '▶'}
            </span>
            <span className="reasoning-label">
              🧠 Reasoning Process
            </span>
            <span className="reasoning-hint">
              {reasoningExpanded ? 'Click to collapse' : 'Click to expand'}
            </span>
          </div>
          
          {reasoningExpanded && (
            <div className="reasoning-content">
              {renderMessageContent(message.reasoning)}
            </div>
          )}
        </div>
      )}

      <div className="message-content">
        {/* Content already has code removed by useChat */}
        {renderMessageContent(message.content)}
        {message.isStreaming && <span className="typing-cursor">▊</span>}
      </div>
    </div>
  );
}

export default MessageItem;