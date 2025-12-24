import React from 'react';

function StatusMessages({ inCallMode, backendStatus, isListening }) {
  return (
    <>
      {/* Call Mode Indicator */}
      {inCallMode && (
        <div style={{
          textAlign: 'center',
          padding: '15px',
          color: '#ff0000',
          fontSize: '1em',
          fontWeight: 'bold',
          background: 'rgba(255, 0, 0, 0.1)',
          border: '2px solid #ff0000',
          borderRadius: '8px',
          margin: '10px 20px',
          animation: 'pulse 2s infinite'
        }}>
          📞 CALL MODE ACTIVE - Speak anytime! Click 📞 to end call.
        </div>
      )}

      {/* Status Footer */}
      {backendStatus !== 'online' && (
        <div style={{
          textAlign: 'center',
          padding: '10px',
          color: '#ff4444',
          fontSize: '0.9em'
        }}>
          ⚠️ Backend is {backendStatus}. Make sure the server is running on http://localhost:8000
        </div>
      )}

      {isListening && !inCallMode && (
        <div style={{
          textAlign: 'center',
          padding: '10px',
          color: '#00ff00',
          fontSize: '0.9em'
        }}>
          🎤 Listening... Speak now!
        </div>
      )}
    </>
  );
}

export default StatusMessages;