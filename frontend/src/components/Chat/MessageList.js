import React from 'react';
import MessageItem from './MessageItem';

function MessageList({ messages, loading, messagesEndRef, renderMessageContent }) {
  return (
    <div className="messages-container">
      {messages.length === 0 ? (
        <div className="welcome-screen">
          <div className="welcome-text">
            <h2>Welcome, Sir.</h2>
            <p>How may I assist you today?</p>
            <div style={{marginTop: '20px', fontSize: '0.9em', opacity: 0.7}}>
              <p>💡 Try commands:</p>
              <p><code>remember# [info]</code> - Save personal info</p>
              <p><code>show-memory#</code> - View saved info</p>
              <p><code>history-stats#</code> - View RAG stats</p>
              <p style={{marginTop: '10px'}}>🎤 Click microphone for single voice input</p>
              <p>📞 Click call button for continuous voice conversation</p>
            </div>
          </div>
        </div>
      ) : (
        messages.map((msg, index) => (
          <MessageItem 
            key={index} 
            message={msg} 
            renderMessageContent={renderMessageContent}
          />
        ))
      )}

      {/* ✅ REMOVED: Redundant typing indicator - already shown in MessageItem when isStreaming is true */}

      <div ref={messagesEndRef} />
    </div>
  );
}

export default MessageList;