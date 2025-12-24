/**
 * App Effects Hook
 * Manages side effects (auto-scroll, auto-focus, auto-open)
 */

import { useEffect } from 'react';

/**
 * Hook for managing app-level side effects
 * 
 * @param {Object} deps - Dependencies for effects
 * @param {Array} deps.messages - Chat messages array
 * @param {boolean} deps.loading - Loading state
 * @param {boolean} deps.inCallMode - Call mode state
 * @param {string} deps.currentCode - Current code content
 * @param {Function} deps.scrollToBottom - Scroll function
 * @param {Function} deps.focusInput - Focus input function
 * @param {Function} deps.openCodePanel - Open code panel function
 */
export const useAppEffects = ({
  messages,
  loading,
  inCallMode,
  currentCode,
  scrollToBottom,
  focusInput,
  openCodePanel
}) => {
  
  // Auto-scroll when messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages, scrollToBottom]);
  
  // Auto-focus input (but not during call mode)
  useEffect(() => {
    if (!inCallMode) {
      focusInput();
    }
  }, [messages, loading, inCallMode, focusInput]);
  
  // Auto-open code panel when code is detected
  useEffect(() => {
    if (currentCode) {
      openCodePanel();
      console.log('📝 Code detected! Opening panel automatically...');
    }
  }, [currentCode, openCodePanel]);
};