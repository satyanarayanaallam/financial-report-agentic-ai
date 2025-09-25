"""
Data Retrieval Agent - Handles SQL queries and data fetching from financial databases.
"""

from crewai import Agent
from tools.sql_tool import SQLTool

class DataRetrievalAgent:
    """Agent responsible for retrieving financial data from databases."""
    
    def __init__(self, llm):
        self.agent = Agent(
            role="Financial Data Retrieval Specialist",
            goal="Efficiently retrieve relevant financial data from databases using optimized SQL queries",
            backstory="""You are a database expert with deep knowledge of financial data structures.
            You can write complex SQL queries to extract exactly the data needed for financial reports,
            ensuring data accuracy and query performance.""",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            tools=[SQLTool()]
        )
    
    def retrieve_financial_data(self, query_requirements: dict) -> dict:
        """
        Retrieve financial data based on specific requirements.
        
        Args:
            query_requirements: Dictionary containing data retrieval specifications
            
        Returns:
            dict: Retrieved financial data
        """
        # This will be implemented with actual data retrieval logic
        pass
