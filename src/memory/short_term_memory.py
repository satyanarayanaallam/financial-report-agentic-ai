"""
Short-term Memory - Handles session context and temporary data storage.
"""

from typing import Dict, Any, Optional
import json
import os
from datetime import datetime, timedelta

class ShortTermMemory:
    """Manages short-term memory for the current session."""
    
    def __init__(self, session_id: str = None):
        self.session_id = session_id or f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.memory_file = f"data/memory_{self.session_id}.json"
        self.data = {
            "session_id": self.session_id,
            "created_at": datetime.now().isoformat(),
            "context": {},
            "agent_states": {},
            "workflow_state": {}
        }
        self._load_memory()
    
    def _load_memory(self):
        """Load existing memory data if available."""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r') as f:
                    self.data = json.load(f)
            except Exception as e:
                print(f"Error loading memory: {e}")
    
    def _save_memory(self):
        """Save memory data to file."""
        try:
            os.makedirs(os.path.dirname(self.memory_file), exist_ok=True)
            with open(self.memory_file, 'w') as f:
                json.dump(self.data, f, indent=2)
        except Exception as e:
            print(f"Error saving memory: {e}")
    
    def store_context(self, key: str, value: Any):
        """Store context information."""
        self.data["context"][key] = {
            "value": value,
            "timestamp": datetime.now().isoformat()
        }
        self._save_memory()
    
    def get_context(self, key: str) -> Optional[Any]:
        """Retrieve context information."""
        if key in self.data["context"]:
            return self.data["context"][key]["value"]
        return None
    
    def store_agent_state(self, agent_name: str, state: Dict[str, Any]):
        """Store agent state information."""
        self.data["agent_states"][agent_name] = {
            "state": state,
            "timestamp": datetime.now().isoformat()
        }
        self._save_memory()
    
    def get_agent_state(self, agent_name: str) -> Optional[Dict[str, Any]]:
        """Retrieve agent state information."""
        if agent_name in self.data["agent_states"]:
            return self.data["agent_states"][agent_name]["state"]
        return None
    
    def update_workflow_state(self, state: Dict[str, Any]):
        """Update workflow state."""
        self.data["workflow_state"].update(state)
        self.data["workflow_state"]["last_updated"] = datetime.now().isoformat()
        self._save_memory()
    
    def get_workflow_state(self) -> Dict[str, Any]:
        """Get current workflow state."""
        return self.data["workflow_state"]
    
    def clear_expired_data(self, max_age_hours: int = 24):
        """Clear data older than specified hours."""
        cutoff_time = datetime.now() - timedelta(hours=max_age_hours)
        
        # Clear expired context
        expired_keys = []
        for key, data in self.data["context"].items():
            if datetime.fromisoformat(data["timestamp"]) < cutoff_time:
                expired_keys.append(key)
        
        for key in expired_keys:
            del self.data["context"][key]
        
        self._save_memory()
    
    def get_session_summary(self) -> Dict[str, Any]:
        """Get a summary of the current session."""
        return {
            "session_id": self.session_id,
            "created_at": self.data["created_at"],
            "context_keys": list(self.data["context"].keys()),
            "agent_states": list(self.data["agent_states"].keys()),
            "workflow_state": self.data["workflow_state"]
        }
