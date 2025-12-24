import React from "react";
import '../../styles/themes/hacker-theme.css';

export default function Sidebar({ isOpen, toggleSidebar }) {
  return (
    <div className={`sidebar ${isOpen ? "open" : ""}`}>
      <div className="sidebar-header">
        <h2>⚙️ MENU</h2>
        <button className="close-btn" onClick={toggleSidebar}>✖</button>
      </div>

      <div className="sidebar-content">
        <button className="sidebar-btn">📄 New Chat</button>
        <button className="sidebar-btn">🧠 Models</button>
        <button className="sidebar-btn">📦 Saved Chats</button>
        <button className="sidebar-btn">🛠 Settings</button>
        <button className="sidebar-btn">💾 Export Chat</button>
      </div>

      <div className="sidebar-footer">
        <p>J.A.R.V.I.S SYSTEM v1.0</p>
      </div>
    </div>
  );
}
