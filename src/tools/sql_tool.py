"""
SQL Tool - Handles database connections and query execution.
"""

from crewai_tools import BaseTool
from sqlalchemy import create_engine, text
import pandas as pd
import os
from typing import Dict, Any

class SQLTool(BaseTool):
    """Tool for executing SQL queries against financial databases."""
    
    name: str = "SQL Database Tool"
    description: str = "Execute SQL queries to retrieve financial data from databases"
    
    def __init__(self):
        super().__init__()
        self.engine = None
        self._setup_connection()
    
    def _setup_connection(self):
        """Setup database connection using environment variables."""
        try:
            db_host = os.getenv('DB_HOST', 'localhost')
            db_port = os.getenv('DB_PORT', '5432')
            db_user = os.getenv('DB_USER', 'user')
            db_password = os.getenv('DB_PASSWORD', 'pass')
            db_name = os.getenv('DB_NAME', 'financial_db')
            
            connection_string = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
            self.engine = create_engine(connection_string)
        except Exception as e:
            print(f"Database connection setup failed: {e}")
    
    def _run(self, query: str) -> Dict[str, Any]:
        """
        Execute a SQL query and return results.
        
        Args:
            query: SQL query string
            
        Returns:
            dict: Query results and metadata
        """
        try:
            if not self.engine:
                return {"error": "Database connection not available"}
            
            with self.engine.connect() as connection:
                result = pd.read_sql(text(query), connection)
                return {
                    "data": result.to_dict('records'),
                    "columns": result.columns.tolist(),
                    "row_count": len(result),
                    "status": "success"
                }
        except Exception as e:
            return {"error": str(e), "status": "failed"}
