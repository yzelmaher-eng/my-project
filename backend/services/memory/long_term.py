"""
Long-Term Memory - Persistent personal information storage
Handles facts, preferences, and user data across sessions
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class LongTermMemory:
    """Manages persistent personal information (survives restarts)"""
    
    def __init__(self, filepath: str = "data/personal_info.json"):
        """
        Initialize long-term memory with file-based persistence
        
        Args:
            filepath: Path to JSON file for storing personal info
        """
        self.filepath = filepath
        self.data: List[Dict] = []
        self._ensure_directory()
        self._load()
    
    def _ensure_directory(self) -> None:
        """Create data directory if it doesn't exist"""
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
    
    def _load(self) -> None:
        """Load personal info from JSON file"""
        if not os.path.exists(self.filepath):
            self.data = []
            self._save()
        else:
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    self.data = json.load(f)
            except json.JSONDecodeError:
                self.data = []
                self._save()
    
    def _save(self) -> None:
        """Save personal info to JSON file"""
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)
    
    def add(self, info: str) -> str:
        """
        Store new personal information
        
        Args:
            info: Information to store
            
        Returns:
            Confirmation message with entry ID
        """
        entry = {
            "info": info,
            "timestamp": datetime.now().isoformat(),
            "id": len(self.data) + 1
        }
        self.data.append(entry)
        self._save()
        return f"✅ Information saved! (Entry #{entry['id']})"
    
    def get_all(self) -> List[Dict]:
        """
        Get all stored personal information
        
        Returns:
            List of all entries
        """
        return self.data
    
    def get_by_id(self, entry_id: int) -> Optional[Dict]:
        """
        Get specific entry by ID
        
        Args:
            entry_id: ID of entry to retrieve
            
        Returns:
            Entry dict or None if not found
        """
        for entry in self.data:
            if entry.get("id") == entry_id:
                return entry
        return None
    
    def search(self, query: str) -> List[Dict]:
        """
        Search personal info by keyword
        
        Args:
            query: Search term
            
        Returns:
            List of matching entries
        """
        query_lower = query.lower()
        return [
            entry for entry in self.data 
            if query_lower in entry["info"].lower()
        ]
    
    def delete(self, entry_id: int) -> str:
        """
        Delete specific entry by ID
        
        Args:
            entry_id: ID of entry to delete
            
        Returns:
            Confirmation message
        """
        self.data = [entry for entry in self.data if entry.get("id") != entry_id]
        self._save()
        return f"✅ Entry #{entry_id} deleted!"
    
    def clear(self) -> str:
        """
        Clear all personal information
        
        Returns:
            Confirmation message
        """
        self.data = []
        self._save()
        return "✅ All personal memory cleared!"
    
    def get_context_for_llm(self) -> str:
        """
        Format personal info for injection into system prompt
        
        Returns:
            Formatted string for LLM context
        """
        if not self.data:
            return ""
        
        context = "\n\n📋 PERSONAL INFORMATION ABOUT USER:\n"
        for entry in self.data:
            context += f"- {entry['info']}\n"
        
        return context
    
    def get_summary(self) -> Dict:
        """
        Get summary statistics about stored memories
        
        Returns:
            Dictionary with total count and entry list
        """
        return {
            "total_entries": len(self.data),
            "entries": self.data,
            "storage_path": self.filepath,
            "last_modified": datetime.fromtimestamp(
                os.path.getmtime(self.filepath)
            ).isoformat() if os.path.exists(self.filepath) else None
        }