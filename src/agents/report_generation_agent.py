"""
Report Generation Agent - Creates natural language summaries and visualizations.
"""

from crewai import Agent
from tools.visualization_tool import VisualizationTool
from tools.report_writer_tool import ReportWriterTool

class ReportGenerationAgent:
    """Agent responsible for generating natural language reports and visualizations."""
    
    def __init__(self, llm):
        self.agent = Agent(
            role="Financial Report Writer",
            goal="Generate comprehensive, accurate, and well-structured financial reports with visualizations",
            backstory="""You are an expert financial writer with the ability to translate complex
            financial data into clear, actionable insights. You create professional reports that
            are both technically accurate and accessible to various stakeholders.""",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            tools=[VisualizationTool(), ReportWriterTool()]
        )
    
    def generate_report(self, processed_data: dict, report_specifications: dict) -> dict:
        """
        Generate a comprehensive financial report with text and visualizations.
        
        Args:
            processed_data: Processed financial data
            report_specifications: Requirements for the report format and content
            
        Returns:
            dict: Generated report with text, charts, and metadata
        """
        # This will be implemented with actual report generation logic
        pass
