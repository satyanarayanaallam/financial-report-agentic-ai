"""
Visualization Tool - Creates charts and graphs for financial reports.
"""

from crewai_tools import BaseTool
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import os
from typing import Dict, Any

class VisualizationTool(BaseTool):
    """Tool for creating financial visualizations and charts."""
    
    name: str = "Financial Visualization Tool"
    description: str = "Create charts, graphs, and visualizations for financial data"
    
    def _run(self, chart_type: str, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """
        Create visualizations for financial data.
        
        Args:
            chart_type: Type of chart to create (line, bar, pie, etc.)
            data: Data dictionary containing the dataset
            **kwargs: Additional parameters for chart customization
            
        Returns:
            dict: Chart file path and metadata
        """
        try:
            df = pd.DataFrame(data.get('data', []))
            
            if chart_type == "line":
                return self._create_line_chart(df, **kwargs)
            elif chart_type == "bar":
                return self._create_bar_chart(df, **kwargs)
            elif chart_type == "pie":
                return self._create_pie_chart(df, **kwargs)
            elif chart_type == "scatter":
                return self._create_scatter_plot(df, **kwargs)
            else:
                return {"error": f"Unknown chart type: {chart_type}"}
                
        except Exception as e:
            return {"error": str(e), "status": "failed"}
    
    def _create_line_chart(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Create a line chart for time series data."""
        x_column = kwargs.get('x_column', df.columns[0])
        y_column = kwargs.get('y_column', df.columns[1])
        title = kwargs.get('title', 'Financial Trend')
        
        fig = px.line(df, x=x_column, y=y_column, title=title)
        
        chart_path = f"data/charts/line_chart_{len(os.listdir('data/charts')) + 1}.html"
        fig.write_html(chart_path)
        
        return {
            "chart_path": chart_path,
            "chart_type": "line",
            "status": "success"
        }
    
    def _create_bar_chart(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Create a bar chart for categorical data."""
        x_column = kwargs.get('x_column', df.columns[0])
        y_column = kwargs.get('y_column', df.columns[1])
        title = kwargs.get('title', 'Financial Comparison')
        
        fig = px.bar(df, x=x_column, y=y_column, title=title)
        
        chart_path = f"data/charts/bar_chart_{len(os.listdir('data/charts')) + 1}.html"
        fig.write_html(chart_path)
        
        return {
            "chart_path": chart_path,
            "chart_type": "bar",
            "status": "success"
        }
    
    def _create_pie_chart(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Create a pie chart for proportional data."""
        values_column = kwargs.get('values_column', df.columns[0])
        names_column = kwargs.get('names_column', df.columns[1])
        title = kwargs.get('title', 'Financial Distribution')
        
        fig = px.pie(df, values=values_column, names=names_column, title=title)
        
        chart_path = f"data/charts/pie_chart_{len(os.listdir('data/charts')) + 1}.html"
        fig.write_html(chart_path)
        
        return {
            "chart_path": chart_path,
            "chart_type": "pie",
            "status": "success"
        }
    
    def _create_scatter_plot(self, df: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Create a scatter plot for correlation analysis."""
        x_column = kwargs.get('x_column', df.columns[0])
        y_column = kwargs.get('y_column', df.columns[1])
        title = kwargs.get('title', 'Financial Correlation')
        
        fig = px.scatter(df, x=x_column, y=y_column, title=title)
        
        chart_path = f"data/charts/scatter_plot_{len(os.listdir('data/charts')) + 1}.html"
        fig.write_html(chart_path)
        
        return {
            "chart_path": chart_path,
            "chart_type": "scatter",
            "status": "success"
        }
