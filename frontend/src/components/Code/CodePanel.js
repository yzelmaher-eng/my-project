import React, { useState, useEffect, useRef } from 'react';
import './CodePanel.css';


function CodePanel({ isOpen, onClose, code, language, title }) {
  const [copied, setCopied] = useState(false);
  const [output, setOutput] = useState('');
  const [isRunning, setIsRunning] = useState(false);
  const [executionHistory, setExecutionHistory] = useState([]);
  
  // 🆕 Streaming state
  const [displayedCode, setDisplayedCode] = useState('');
  const [isStreaming, setIsStreaming] = useState(false);
  const streamingRef = useRef(false);
  const timeoutRef = useRef(null);

  // 🆕 Editable code state
  const [editableCode, setEditableCode] = useState('');
  const [isEditing, setIsEditing] = useState(false);

  // 🆕 Terminal mode
  const [showTerminal, setShowTerminal] = useState(false);
  const terminalRef = useRef(null);

  // ✅ NEW: Code display ref for auto-scroll
  const codeDisplayRef = useRef(null);

  // 🆕 Package installer
  const [showPackageInstaller, setShowPackageInstaller] = useState(false);
  const [packageName, setPackageName] = useState('');
  const [isInstalling, setIsInstalling] = useState(false);
  const [installedPackages, setInstalledPackages] = useState([]);

  // 🆕 Stream the code when it changes
  useEffect(() => {
    if (!isOpen || !code) return;

    // Clear any existing streaming
    if (timeoutRef.current) {
      clearTimeout(timeoutRef.current);
    }

    // Reset and start streaming
    setDisplayedCode('');
    setEditableCode(code);
    setIsStreaming(true);
    streamingRef.current = true;

    let currentIndex = 0;
    const streamSpeed = 10; // Fast streaming

    const streamNextChunk = () => {
      if (!streamingRef.current) return;

      if (currentIndex < code.length) {
        const chunkSize = Math.floor(Math.random() * 3) + 1;
        const nextChunk = code.slice(currentIndex, currentIndex + chunkSize);
        
        setDisplayedCode(prev => prev + nextChunk);
        currentIndex += chunkSize;

        timeoutRef.current = setTimeout(streamNextChunk, streamSpeed);
      } else {
        setIsStreaming(false);
        streamingRef.current = false;
      }
    };

    streamNextChunk();

    return () => {
      streamingRef.current = false;
      if (timeoutRef.current) {
        clearTimeout(timeoutRef.current);
      }
    };
  }, [code, isOpen]);

  // ✅ NEW: Auto-scroll code display while streaming
  useEffect(() => {
    if (isStreaming && codeDisplayRef.current) {
      codeDisplayRef.current.scrollTop = codeDisplayRef.current.scrollHeight;
    }
  }, [displayedCode, isStreaming]);

  // Auto-scroll terminal
  useEffect(() => {
    if (terminalRef.current) {
      terminalRef.current.scrollTop = terminalRef.current.scrollHeight;
    }
  }, [output, executionHistory]);

  const copyToClipboard = () => {
    navigator.clipboard.writeText(isEditing ? editableCode : code);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const runCode = async () => {
    if (isStreaming) {
      alert('⏳ Please wait for code to finish loading...');
      return;
    }

    const codeToRun = isEditing ? editableCode : code;

    setIsRunning(true);
    setShowTerminal(true);
    
    const timestamp = new Date().toLocaleTimeString();
    const runInfo = `\n${'='.repeat(50)}\n▶ Running at ${timestamp}...\n${'='.repeat(50)}\n`;
    
    setOutput(prev => prev + runInfo);

    try {
      const response = await fetch('http://localhost:8000/api/execute-direct', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code: codeToRun })
      });

      const data = await response.json();
      
      let result;
      if (data.success) {
        result = `✅ Success!\n\n${data.output || '(no output)'}`;
        setExecutionHistory(prev => [...prev, {
          timestamp,
          success: true,
          output: data.output || '(no output)'
        }]);
      } else {
        result = `❌ Error:\n\n${data.error || 'Unknown error'}`;
        setExecutionHistory(prev => [...prev, {
          timestamp,
          success: false,
          error: data.error || 'Unknown error'
        }]);
      }
      
      setOutput(prev => prev + result + '\n');
      
    } catch (error) {
      const errorMsg = `❌ Failed to execute:\n${error.message}`;
      setOutput(prev => prev + errorMsg + '\n');
      setExecutionHistory(prev => [...prev, {
        timestamp,
        success: false,
        error: error.message
      }]);
    } finally {
      setIsRunning(false);
    }
  };

  const clearTerminal = () => {
    setOutput('');
    setExecutionHistory([]);
  };

  const skipStreaming = () => {
    streamingRef.current = false;
    if (timeoutRef.current) {
      clearTimeout(timeoutRef.current);
    }
    setDisplayedCode(code);
    setEditableCode(code);
    setIsStreaming(false);
  };

  const toggleEdit = () => {
    if (!isEditing) {
      setEditableCode(displayedCode);
    }
    setIsEditing(!isEditing);
  };

  const saveCode = () => {
    setDisplayedCode(editableCode);
    setIsEditing(false);
  };

  const resetCode = () => {
    setEditableCode(code);
    setDisplayedCode(code);
    setIsEditing(false);
  };

  const installPackage = async () => {
    if (!packageName.trim()) {
      alert('Please enter a package name');
      return;
    }

    setIsInstalling(true);
    setShowTerminal(true);
    
    const timestamp = new Date().toLocaleTimeString();
    const installInfo = `\n${'='.repeat(50)}\n📦 Installing ${packageName} at ${timestamp}...\n${'='.repeat(50)}\n`;
    
    setOutput(prev => prev + installInfo);

    try {
      const response = await fetch('http://localhost:8000/api/install-package', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ package: packageName.trim() })
      });

      const data = await response.json();
      
      let result;
      if (data.success) {
        result = `✅ Successfully installed ${packageName}!\n\n${data.output || ''}`;
        setInstalledPackages(prev => [...prev, {
          name: packageName,
          timestamp,
          version: data.version || 'unknown'
        }]);
        setPackageName('');
      } else {
        result = `❌ Failed to install ${packageName}:\n\n${data.error || 'Unknown error'}`;
      }
      
      setOutput(prev => prev + result + '\n');
      
    } catch (error) {
      const errorMsg = `❌ Installation failed:\n${error.message}`;
      setOutput(prev => prev + errorMsg + '\n');
    } finally {
      setIsInstalling(false);
    }
  };

  const listInstalledPackages = async () => {
    setShowTerminal(true);
    const listInfo = `\n${'='.repeat(50)}\n📋 Listing installed packages...\n${'='.repeat(50)}\n`;
    setOutput(prev => prev + listInfo);

    try {
      const response = await fetch('http://localhost:8000/api/list-packages');
      const data = await response.json();
      
      if (data.success) {
        setOutput(prev => prev + `\n${data.output}\n`);
      } else {
        setOutput(prev => prev + `❌ Error: ${data.error}\n`);
      }
    } catch (error) {
      setOutput(prev => prev + `❌ Failed: ${error.message}\n`);
    }
  };

  if (!isOpen) return null;

  // Simple syntax highlighter for Python
  const highlightPython = (code) => {
    // This is a basic highlighter - for production use a library like Prism.js
    let highlighted = code;
    
    // Escape HTML
    highlighted = highlighted
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
    
    // Comments (green)
    highlighted = highlighted.replace(
      /(#.*$)/gm,
      '<span style="color: #6a9955;">$1</span>'
    );
    
    // Strings (orange/brown)
    highlighted = highlighted.replace(
      /(".*?"|'.*?')/g,
      '<span style="color: #ce9178;">$1</span>'
    );
    
    // Keywords (blue)
    const keywords = ['def', 'class', 'if', 'else', 'elif', 'for', 'while', 'return', 'import', 'from', 'as', 'try', 'except', 'finally', 'with', 'lambda', 'pass', 'break', 'continue', 'and', 'or', 'not', 'in', 'is'];
    keywords.forEach(keyword => {
      const regex = new RegExp(`\\b(${keyword})\\b`, 'g');
      highlighted = highlighted.replace(regex, '<span style="color: #569cd6;">$1</span>');
    });
    
    // Built-ins (cyan)
    const builtins = ['True', 'False', 'None', 'self', 'print', 'input', 'len', 'range', 'str', 'int', 'float', 'list', 'dict', 'tuple', 'set'];
    builtins.forEach(builtin => {
      const regex = new RegExp(`\\b(${builtin})\\b`, 'g');
      highlighted = highlighted.replace(regex, '<span style="color: #4ec9b0;">$1</span>');
    });
    
    // Numbers (light green)
    highlighted = highlighted.replace(
      /\b(\d+\.?\d*)\b/g,
      '<span style="color: #b5cea8;">$1</span>'
    );
    
    // Functions (yellow) - matches word followed by (
    highlighted = highlighted.replace(
      /\b([a-zA-Z_][a-zA-Z0-9_]*)\s*(?=\()/g,
      '<span style="color: #dcdcaa;">$1</span>'
    );
    
    return highlighted;
  };

  return (
    <div className="code-panel-overlay">
      <div className="code-panel">
        {/* Header */}
        <div className="code-panel-header">
          <div className="code-panel-title">
            <span className="code-icon">💻</span>
            <span>{title || 'Code'}</span>
            <span className="code-language-badge">{language || 'text'}</span>
            {isStreaming && (
              <span className="streaming-indicator">
                ⚡ Streaming...
              </span>
            )}
            {isEditing && (
              <span className="editing-indicator">
                ✏️ Editing
              </span>
            )}
          </div>
          <button className="code-panel-close" onClick={onClose}>
            ✕
          </button>
        </div>

        {/* Actions */}
        <div className="code-panel-actions">
          <button 
            className="code-action-btn copy-btn"
            onClick={copyToClipboard}
            title="Copy code to clipboard"
          >
            {copied ? '✓ Copied!' : '📋 Copy'}
          </button>
          
          {language === 'python' && (
            <>
              <button 
                className="code-action-btn run-btn"
                onClick={runCode}
                disabled={isRunning || isStreaming}
                title="Run Python code"
              >
                {isRunning ? '⏳ Running...' : '▶️ Run'}
              </button>

              <button 
                className="code-action-btn edit-btn"
                onClick={toggleEdit}
                disabled={isStreaming}
                title={isEditing ? "View mode" : "Edit mode"}
              >
                {isEditing ? '👁️ View' : '✏️ Edit'}
              </button>

              {isEditing && (
                <>
                  <button 
                    className="code-action-btn save-btn"
                    onClick={saveCode}
                    title="Save changes"
                  >
                    💾 Save
                  </button>
                  <button 
                    className="code-action-btn reset-btn"
                    onClick={resetCode}
                    title="Reset to original"
                  >
                    ↺ Reset
                  </button>
                </>
              )}
            </>
          )}

          {isStreaming && (
            <button 
              className="code-action-btn skip-btn"
              onClick={skipStreaming}
              title="Skip animation"
            >
              ⏭️ Skip
            </button>
          )}

          <button 
            className="code-action-btn terminal-btn"
            onClick={() => setShowTerminal(!showTerminal)}
            title={showTerminal ? "Hide terminal" : "Show terminal"}
          >
            {showTerminal ? '📊 Hide Terminal' : '🖥️ Show Terminal'}
          </button>

          <button 
            className="code-action-btn package-btn"
            onClick={() => setShowPackageInstaller(!showPackageInstaller)}
            title="Install Python packages"
          >
            📦 Packages
          </button>

          {output && (
            <button 
              className="code-action-btn clear-btn"
              onClick={clearTerminal}
              title="Clear terminal output"
            >
              🗑️ Clear
            </button>
          )}
        </div>

        {/* Package Installer Panel */}
        {showPackageInstaller && (
          <div className="package-installer">
            <div className="package-installer-header">
              <span>📦 Python Package Manager</span>
              <button 
                className="close-installer"
                onClick={() => setShowPackageInstaller(false)}
              >
                ✕
              </button>
            </div>
            
            <div className="package-installer-content">
              <div className="install-form">
                <input
                  type="text"
                  className="package-input"
                  value={packageName}
                  onChange={(e) => setPackageName(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && installPackage()}
                  placeholder="Enter package name (e.g., numpy, pandas, requests)"
                  disabled={isInstalling}
                />
                <button
                  className="install-button"
                  onClick={installPackage}
                  disabled={isInstalling || !packageName.trim()}
                >
                  {isInstalling ? '⏳ Installing...' : '📥 Install'}
                </button>
                <button
                  className="list-packages-button"
                  onClick={listInstalledPackages}
                  disabled={isInstalling}
                >
                  📋 List All
                </button>
              </div>

              {installedPackages.length > 0 && (
                <div className="recently-installed">
                  <div className="section-title">Recently Installed:</div>
                  <div className="package-list">
                    {installedPackages.slice(-5).reverse().map((pkg, idx) => (
                      <div key={idx} className="package-item">
                        <span className="package-name">✅ {pkg.name}</span>
                        <span className="package-time">{pkg.timestamp}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              <div className="quick-install">
                <div className="section-title">Quick Install:</div>
                <div className="quick-buttons">
                  {['numpy', 'pandas', 'requests', 'matplotlib', 'pillow', 'opencv-python'].map(pkg => (
                    <button
                      key={pkg}
                      className="quick-install-btn"
                      onClick={() => {
                        setPackageName(pkg);
                        setTimeout(() => installPackage(), 100);
                      }}
                      disabled={isInstalling}
                    >
                      {pkg}
                    </button>
                  ))}
                </div>
              </div>

              <div className="installer-info">
                <p>💡 <strong>Tips:</strong></p>
                <ul>
                  <li>Install popular packages with one click</li>
                  <li>Specify versions: <code>package==1.2.3</code></li>
                  <li>Multiple packages: Install them one by one</li>
                  <li>Check terminal for installation progress</li>
                </ul>
              </div>
            </div>
          </div>
        )}

        {/* Code Display / Editor */}
        <div className={`code-panel-content ${showTerminal ? 'with-terminal' : ''}`}>
          {isEditing ? (
            <textarea
              className="code-editor"
              value={editableCode}
              onChange={(e) => setEditableCode(e.target.value)}
              spellCheck={false}
              autoComplete="off"
              placeholder="// Edit your code here..."
            />
          ) : (
            <pre className="code-display" ref={codeDisplayRef}>
              <code dangerouslySetInnerHTML={{ 
                __html: language === 'python' ? highlightPython(displayedCode) : displayedCode 
              }} />
              {isStreaming && <span className="cursor-blink">|</span>}
            </pre>
          )}
        </div>

        {/* Terminal Output */}
        {showTerminal && (
          <div className="code-terminal" ref={terminalRef}>
            <div className="terminal-header">
              <span>🖥️ Terminal Output</span>
              <div className="terminal-controls">
                <span className="execution-count">
                  Runs: {executionHistory.length}
                </span>
              </div>
            </div>
            <pre className="terminal-content">
              {output || '// Terminal output will appear here...\n// Click "Run" to execute the code'}
            </pre>
          </div>
        )}

        {/* Execution History Sidebar (optional) */}
        {executionHistory.length > 0 && (
          <div className="execution-history">
            <div className="history-header">📜 History</div>
            {executionHistory.slice(-5).reverse().map((run, idx) => (
              <div key={idx} className={`history-item ${run.success ? 'success' : 'error'}`}>
                <span className="history-time">{run.timestamp}</span>
                <span className="history-status">
                  {run.success ? '✅' : '❌'}
                </span>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default CodePanel;