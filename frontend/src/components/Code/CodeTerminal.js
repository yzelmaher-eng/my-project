import React, { useState, useRef, useEffect } from 'react';
import './CodeTerminal.css';

export default function CodeTerminal({ isOpen, onClose }) {
  const [prompt, setPrompt] = useState('');
  const [logs, setLogs] = useState(
    'Welcome to JARVIS Code Executor\nType your request and press Execute...\n'
  );
  const [isRunning, setIsRunning] = useState(false);
  const terminalRef = useRef(null);
  
  // Auto-scroll when logs change
  useEffect(() => {
    if (terminalRef.current) {
      terminalRef.current.scrollTop = terminalRef.current.scrollHeight;
    }
  }, [logs]);
  
  const executeCode = async () => {
    if (!prompt.trim() || isRunning) return;
    
    setIsRunning(true);
    const separator = '='.repeat(60);

    // Use template literals (backticks) for interpolation/newlines
    setLogs(prev => prev + `\n${separator}\n📝 USER REQUEST: ${prompt}\n${separator}\n`);
    const userPrompt = prompt;
    setPrompt('');
    
    try {
      const response = await fetch('http://localhost:8000/api/execute-code', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt: userPrompt })
      });
      
      const result = await response.json();
      
      // Guard for different possible shapes of response
      const resultLogs = result.logs ?? JSON.stringify(result, null, 2);
      const success = typeof result.success === 'boolean' ? result.success : !!result.success;
      
      if (success) {
        setLogs(prev => prev + `${resultLogs}\n\n✅ Execution completed successfully!\n`);
      } else {
        setLogs(prev => prev + `${resultLogs}\n\n❌ Execution failed.\n`);
      }
      
    } catch (error) {
      setLogs(prev => prev + `\n❌ ERROR: ${error.message}\n`);
    } finally {
      setIsRunning(false);
    }
  };
  
  const clearTerminal = () => {
    setLogs('Terminal cleared.\n');
  };
  
  // Allow Enter to execute (while preventing accidental submits with Shift+Enter)
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      executeCode();
    }
  };

  if (!isOpen) return null;
  
  return (
    <div className="code-terminal-overlay" role="dialog" aria-modal="true">
      <div className="code-terminal">
        <div className="terminal-header">
          <span className="terminal-title">⚡ JARVIS Code Executor</span>
          <div className="terminal-controls">
            <button onClick={clearTerminal} className="btn-clear">Clear</button>
            <button onClick={onClose} className="btn-close" aria-label="Close">✕</button>
          </div>
        </div>
        
        <div ref={terminalRef} className="terminal-output" aria-live="polite">
          <pre>{logs}</pre>
        </div>
        
        <div className="terminal-input-area">
          <input
            type="text"
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="What code do you need? (e.g., 'calculate fibonacci sequence')"
            disabled={isRunning}
            className="terminal-input"
          />
          <button
            onClick={executeCode}
            disabled={isRunning || !prompt.trim()}
            className="btn-execute"
            aria-disabled={isRunning || !prompt.trim()}
          >
            {isRunning ? '⏳ Running...' : '▶ Execute'}
          </button>
        </div>
      </div>
    </div>
  );
}
