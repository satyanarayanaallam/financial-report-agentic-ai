"""
Pandas Tool - Handles data processing, aggregation, and analysis.
"""

from crewai_tools import BaseTool
import pandas as pd
import numpy as np
from typing import Dict, Any, List

class PandasTool(BaseTool):
    """Tool for data processing and analysis using Pandas."""
    
    name: str = "Pandas Data Processing Tool"
    description: str = "Process, aggregate, and analyze financial data using Pandas operations"
    
    def _run(self, operation: str, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        Execute pandas operations on financial data.
        
        Args:
            operation: Type of pandas operation to perform
            data: Data dictionary containing the dataset
            **kwargs: Additional parameters for the operation
            
        Returns:
            dict: Processed data and metadata
        """
        try:
            # Convert data to DataFrame
            df = pd.DataFrame(data.get('data', []))
            
            if operation == "aggregate":
                return self._aggregate_data(df, **kwargs)
            elif operation == "calculate_metrics":
                return self._calculate_metrics(df, **kwargs)
            elif operation == "filter":
                return self._filter_data(df, **kwargs)
            elif operation == "group_by":
                return self._group_by(df, **kwargs)
            else:
                return {"error": f"Unknown operation: {operation}"}
                
        except Exception as e:
            return {"error": str(e), "status": "failed"}
    
    def _aggregate_data(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Aggregate data based on specified criteria."""
        group_by = kwargs.get('group_by', [])
        agg_functions = kwargs.get('agg_functions', {})
        
        if group_by:
            result = df.groupby(group_by).agg(agg_functions).reset_index()
        else:
            result = df.agg(agg_functions)
        
        return {
            "data": result.to_dict('records'),
            "columns": result.columns.tolist(),
            "row_count": len(result),
            "status": "success"
        }
    
    def _calculate_metrics(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Calculate financial metrics."""
        metrics = {}
        
        # Basic financial metrics
        if 'revenue' in df.columns:
            metrics['total_revenue'] = df['revenue'].sum()
            metrics['avg_revenue'] = df['revenue'].mean()
        
        if 'profit' in df.columns:
            metrics['total_profit'] = df['profit'].sum()
            metrics['profit_margin'] = (df['profit'].sum() / df['revenue'].sum()) * 100
        
        return {
            "metrics": metrics,
            "status": "success"
        }
    
    def _filter_data(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Filter data based on conditions."""
        conditions = kwargs.get('conditions', {})
        
        for column, condition in conditions.items():
            if column in df.columns:
                df = df[df[column] == condition]
        
        return {
            "data": df.to_dict('records'),
            "columns": df.columns.tolist(),
            "row_count": len(df),
            "status": "success"
        }
    
    def _group_by(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Group data by specified columns."""
        group_columns = kwargs.get('group_columns', [])
        
        if group_columns:
            result = df.groupby(group_columns).sum().reset_index()
        else:
            result = df
        
        return {
            "data": result.to_dict('records'),
            "columns": result.columns.tolist(),
            "row_count": len(result),
            "status": "success"
        }
