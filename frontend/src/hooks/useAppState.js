/**
 * App State Hook
 * Manages all application-level state
 */

import { useState, useRef } from 'react';

export const useAppState = () => {
  // UI State
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [codeTerminalOpen, setCodeTerminalOpen] = useState(false);
  const [codePanelOpen, setCodePanelOpen] = useState(false);
  
  // Refs
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);
  const codePanelOpenedRef = useRef(false);
  
  // Actions
  const toggleSidebar = () => setSidebarOpen(prev => !prev);
  
  const openCodeTerminal = () => setCodeTerminalOpen(true);
  const closeCodeTerminal = () => setCodeTerminalOpen(false);
  
  const openCodePanel = () => setCodePanelOpen(true);
  const closeCodePanel = () => {
    setCodePanelOpen(false);
    codePanelOpenedRef.current = false;
  };
  
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };
  
  const focusInput = () => {
    inputRef.current?.focus();
  };
  
  return {
    // State
    sidebarOpen,
    codeTerminalOpen,
    codePanelOpen,
    
    // Refs
    messagesEndRef,
    inputRef,
    codePanelOpenedRef,
    
    // Actions
    toggleSidebar,
    openCodeTerminal,
    closeCodeTerminal,
    openCodePanel,
    closeCodePanel,
    scrollToBottom,
    focusInput
  };
};