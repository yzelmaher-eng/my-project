/**
 * Message Renderer
 * Handles rendering of chat message content
 */

import React from 'react';

/**
 * Render message content
 * Content is pre-processed by useChat hook (code blocks already removed)
 * 
 * @param {string} content - Message content to render
 * @returns {JSX.Element} Rendered message
 */
export const renderMessageContent = (content) => {
  // Content is already cleaned (no code blocks) by useChat hook
  // Just render as plain text
  return <div className="message-text">{content}</div>;
};

/**
 * Render message with markdown support (future enhancement)
 * 
 * @param {string} content - Message content
 * @returns {JSX.Element} Rendered message with markdown
 */
export const renderMessageWithMarkdown = (content) => {
  // Future: Add markdown parsing here
  // For now, same as basic render
  return renderMessageContent(content);
};

/**
 * Render code block (extracted separately)
 * 
 * @param {string} code - Code content
 * @param {string} language - Programming language
 * @returns {JSX.Element} Rendered code block
 */
export const renderCodeBlock = (code, language) => {
  return (
    <pre className={`code-block language-${language}`}>
      <code>{code}</code>
    </pre>
  );
};