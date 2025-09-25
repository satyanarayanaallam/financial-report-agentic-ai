"""
Settings and Configuration - Manages application settings and LLM configuration.
"""

import os
from dotenv import load_dotenv
from typing import Optional
from openai import OpenAI
from anthropic import Anthropic

class Settings:
    """Application settings and configuration management."""
    
    def __init__(self):
        load_dotenv()
        self.openrouter_api_key = os.getenv('OPENROUTER_API_KEY')
        self.db_host = os.getenv('DB_HOST', 'localhost')
        self.db_port = os.getenv('DB_PORT', '5432')
        self.db_user = os.getenv('DB_USER', 'user')
        self.db_password = os.getenv('DB_PASSWORD', 'pass')
        self.db_name = os.getenv('DB_NAME', 'financial_db')
        
        # LLM Configuration
        self.default_model = os.getenv('DEFAULT_MODEL', 'nvidia/nemotron-nano-9b-v2:free')
        self.max_tokens = int(os.getenv('MAX_TOKENS', '4000'))
        self.temperature = float(os.getenv('TEMPERATURE', '0.1'))
        
        # Workflow Configuration
        self.max_iterations = int(os.getenv('MAX_ITERATIONS', '10'))
        self.enable_memory = os.getenv('ENABLE_MEMORY', 'true').lower() == 'true'
        self.enable_validation = os.getenv('ENABLE_VALIDATION', 'true').lower() == 'true'
        
        # File Paths
        self.data_dir = os.getenv('DATA_DIR', 'data')
        self.reports_dir = os.getenv('REPORTS_DIR', 'data/reports')
        self.charts_dir = os.getenv('CHARTS_DIR', 'data/charts')
        self.templates_dir = os.getenv('TEMPLATES_DIR', 'data/templates')
    
    def get_llm(self):
        """Get configured LLM instance."""
        if not self.openrouter_api_key:
            raise ValueError("OPENROUTER_API_KEY not found in environment variables")
        
        # Configure OpenAI client for OpenRouter
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.openrouter_api_key
        )
        
        return client
    
    def get_model_config(self) -> dict:
        """Get model configuration for CrewAI."""
        return {
            "model": self.default_model,
            "api_key": self.openrouter_api_key,
            "base_url": "https://openrouter.ai/api/v1",
            "temperature": self.temperature,
            "max_tokens": self.max_tokens
        }
    
    def get_database_config(self) -> dict:
        """Get database configuration."""
        return {
            "host": self.db_host,
            "port": self.db_port,
            "user": self.db_user,
            "password": self.db_password,
            "dbname": self.db_name
        }
    
    def get_workflow_config(self) -> dict:
        """Get workflow configuration."""
        return {
            "max_iterations": self.max_iterations,
            "enable_memory": self.enable_memory,
            "enable_validation": self.enable_validation
        }
    
    def validate_config(self) -> list:
        """Validate configuration and return any issues."""
        issues = []
        
        if not self.openrouter_api_key:
            issues.append("OPENROUTER_API_KEY is required")
        
        if not os.path.exists(self.data_dir):
            try:
                os.makedirs(self.data_dir, exist_ok=True)
            except Exception as e:
                issues.append(f"Cannot create data directory: {e}")
        
        if not os.path.exists(self.reports_dir):
            try:
                os.makedirs(self.reports_dir, exist_ok=True)
            except Exception as e:
                issues.append(f"Cannot create reports directory: {e}")
        
        if not os.path.exists(self.charts_dir):
            try:
                os.makedirs(self.charts_dir, exist_ok=True)
            except Exception as e:
                issues.append(f"Cannot create charts directory: {e}")
        
        return issues
    
    def get_available_models(self) -> list:
        """Get list of available models on OpenRouter."""
        # This would typically make an API call to get available models
        # For now, returning a static list of common models
        return [
            "openai/gpt-4",
            "openai/gpt-4-turbo",
            "openai/gpt-3.5-turbo",
            "anthropic/claude-3-opus",
            "anthropic/claude-3-sonnet",
            "anthropic/claude-3-haiku",
            "meta-llama/llama-2-70b-chat",
            "mistralai/mistral-7b-instruct",
            "google/gemini-pro"
        ]
    
    def update_setting(self, key: str, value: str):
        """Update a setting value."""
        if hasattr(self, key):
            setattr(self, key, value)
        else:
            raise ValueError(f"Unknown setting: {key}")
    
    def get_setting(self, key: str) -> Optional[str]:
        """Get a setting value."""
        return getattr(self, key, None)
