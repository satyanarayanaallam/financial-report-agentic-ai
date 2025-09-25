"""
Planner Agent - Breaks down high-level financial report goals into specific tasks.
"""

from crewai import Agent
from tools.sql_tool import SQLTool
from tools.pandas_tool import PandasTool

class PlannerAgent:
    """Agent responsible for planning and breaking down financial report generation tasks."""
    
    def __init__(self, llm):
        self.agent = Agent(
            role="Financial Report Planner",
            goal="Break down high-level financial report requests into specific, actionable tasks",
            backstory="""You are an experienced financial analyst with expertise in 
            breaking down complex reporting requirements into manageable tasks. You understand 
            the data flow from raw financial data to final reports and can create detailed 
            execution plans.""",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            tools=[SQLTool(), PandasTool()]
        )
    
    def create_execution_plan(self, report_request: str) -> dict:
        """
        Create a detailed execution plan for generating a financial report.
        
        Args:
            report_request: High-level description of the report needed
            
        Returns:
            dict: Detailed execution plan with tasks and dependencies
        """
        # This will be implemented with the actual planning logic
        pass
