"""
Long-term Memory - Handles historical reports, templates, and persistent data.
"""

from typing import Dict, Any, List, Optional
import json
import os
from datetime import datetime
import sqlite3

class LongTermMemory:
    """Manages long-term memory for historical data and templates."""
    
    def __init__(self, db_path: str = "data/long_term_memory.db"):
        self.db_path = db_path
        self.templates_dir = "data/templates"
        self.reports_dir = "data/reports"
        self._setup_database()
        self._ensure_directories()
    
    def _setup_database(self):
        """Setup SQLite database for long-term memory."""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Create tables
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS reports (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    report_id TEXT UNIQUE,
                    title TEXT,
                    type TEXT,
                    content TEXT,
                    metadata TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS templates (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    template_id TEXT UNIQUE,
                    name TEXT,
                    category TEXT,
                    content TEXT,
                    metadata TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS learning_data (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT,
                    agent_name TEXT,
                    action TEXT,
                    result TEXT,
                    feedback TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
    
    def _ensure_directories(self):
        """Ensure required directories exist."""
        os.makedirs(self.templates_dir, exist_ok=True)
        os.makedirs(self.reports_dir, exist_ok=True)
    
    def store_report(self, report_id: str, title: str, report_type: str, 
                    content: Dict[str, Any], metadata: Dict[str, Any] = None):
        """Store a generated report in long-term memory."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO reports 
                (report_id, title, type, content, metadata, updated_at)
                VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            ''', (
                report_id,
                title,
                report_type,
                json.dumps(content),
                json.dumps(metadata or {})
            ))
            
            conn.commit()
    
    def get_report(self, report_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a stored report."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT title, type, content, metadata, created_at, updated_at
                FROM reports WHERE report_id = ?
            ''', (report_id,))
            
            result = cursor.fetchone()
            if result:
                return {
                    "title": result[0],
                    "type": result[1],
                    "content": json.loads(result[2]),
                    "metadata": json.loads(result[3]),
                    "created_at": result[4],
                    "updated_at": result[5]
                }
            return None
    
    def list_reports(self, limit: int = 10) -> List[Dict[str, Any]]:
        """List recent reports."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT report_id, title, type, created_at
                FROM reports 
                ORDER BY created_at DESC 
                LIMIT ?
            ''', (limit,))
            
            results = cursor.fetchall()
            return [
                {
                    "report_id": row[0],
                    "title": row[1],
                    "type": row[2],
                    "created_at": row[3]
                }
                for row in results
            ]
    
    def store_template(self, template_id: str, name: str, category: str,
                      content: Dict[str, Any], metadata: Dict[str, Any] = None):
        """Store a report template."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO templates 
                (template_id, name, category, content, metadata, updated_at)
                VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            ''', (
                template_id,
                name,
                category,
                json.dumps(content),
                json.dumps(metadata or {})
            ))
            
            conn.commit()
    
    def get_template(self, template_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a stored template."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT name, category, content, metadata, created_at, updated_at
                FROM templates WHERE template_id = ?
            ''', (template_id,))
            
            result = cursor.fetchone()
            if result:
                return {
                    "name": result[0],
                    "category": result[1],
                    "content": json.loads(result[2]),
                    "metadata": json.loads(result[3]),
                    "created_at": result[4],
                    "updated_at": result[5]
                }
            return None
    
    def list_templates(self, category: str = None) -> List[Dict[str, Any]]:
        """List available templates, optionally filtered by category."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            if category:
                cursor.execute('''
                    SELECT template_id, name, category, created_at
                    FROM templates 
                    WHERE category = ?
                    ORDER BY created_at DESC
                ''', (category,))
            else:
                cursor.execute('''
                    SELECT template_id, name, category, created_at
                    FROM templates 
                    ORDER BY created_at DESC
                ''')
            
            results = cursor.fetchall()
            return [
                {
                    "template_id": row[0],
                    "name": row[1],
                    "category": row[2],
                    "created_at": row[3]
                }
                for row in results
            ]
    
    def store_learning_data(self, session_id: str, agent_name: str, 
                           action: str, result: str, feedback: str = None):
        """Store learning data from agent interactions."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO learning_data 
                (session_id, agent_name, action, result, feedback)
                VALUES (?, ?, ?, ?, ?)
            ''', (session_id, agent_name, action, result, feedback))
            
            conn.commit()
    
    def get_learning_data(self, agent_name: str = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Retrieve learning data, optionally filtered by agent."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            if agent_name:
                cursor.execute('''
                    SELECT session_id, agent_name, action, result, feedback, created_at
                    FROM learning_data 
                    WHERE agent_name = ?
                    ORDER BY created_at DESC 
                    LIMIT ?
                ''', (agent_name, limit))
            else:
                cursor.execute('''
                    SELECT session_id, agent_name, action, result, feedback, created_at
                    FROM learning_data 
                    ORDER BY created_at DESC 
                    LIMIT ?
                ''', (limit,))
            
            results = cursor.fetchall()
            return [
                {
                    "session_id": row[0],
                    "agent_name": row[1],
                    "action": row[2],
                    "result": row[3],
                    "feedback": row[4],
                    "created_at": row[5]
                }
                for row in results
            ]
