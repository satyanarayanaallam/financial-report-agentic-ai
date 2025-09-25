"""
Financial Report Workflow - Orchestrates the multi-agent collaboration for report generation.
"""

from crewai import Crew, Process
from agents.planner_agent import PlannerAgent
from agents.data_retrieval_agent import DataRetrievalAgent
from agents.data_processing_agent import DataProcessingAgent
from agents.report_generation_agent import ReportGenerationAgent
from agents.validation_agent import ValidationAgent
from memory.short_term_memory import ShortTermMemory
from memory.long_term_memory import LongTermMemory
from config.settings import Settings
import uuid
from typing import Dict, Any

class FinancialReportWorkflow:
    """Main workflow class that orchestrates the financial report generation process."""
    
    def __init__(self):
        self.settings = Settings()
        self.llm = self.settings.get_llm()
        self.short_term_memory = ShortTermMemory()
        self.long_term_memory = LongTermMemory()
        
        # Initialize agents
        self.planner = PlannerAgent(self.llm)
        self.data_retrieval = DataRetrievalAgent(self.llm)
        self.data_processing = DataProcessingAgent(self.llm)
        self.report_generation = ReportGenerationAgent(self.llm)
        self.validation = ValidationAgent(self.llm)
        
        # Create tasks (will be implemented with actual task definitions)
        self.tasks = []
    
    def create_tasks(self, report_request: str) -> list:
        """
        Create tasks for the financial report generation workflow.
        
        Args:
            report_request: High-level description of the report needed
            
        Returns:
            list: List of tasks for the crew to execute
        """
        # This will be implemented with actual task creation logic
        # For now, returning empty list as placeholder
        return []
    
    def run(self, report_request: str = None) -> Dict[str, Any]:
        """
        Run the financial report generation workflow.
        
        Args:
            report_request: High-level description of the report needed
            
        Returns:
            dict: Results of the workflow execution
        """
        try:
            # Generate unique report ID
            report_id = str(uuid.uuid4())
            
            # Store initial request in memory
            self.short_term_memory.store_context("report_request", report_request)
            self.short_term_memory.store_context("report_id", report_id)
            
            # Create tasks
            tasks = self.create_tasks(report_request or "Generate a comprehensive financial report")
            
            # Create and run crew
            crew = Crew(
                agents=[
                    self.planner.agent,
                    self.data_retrieval.agent,
                    self.data_processing.agent,
                    self.report_generation.agent,
                    self.validation.agent
                ],
                tasks=tasks,
                process=Process.sequential,
                verbose=True
            )
            
            # Execute workflow
            result = crew.kickoff()
            
            # Store results in long-term memory
            self.long_term_memory.store_report(
                report_id=report_id,
                title=f"Financial Report - {report_request or 'Generated Report'}",
                report_type="financial_analysis",
                content={"result": str(result)},
                metadata={
                    "workflow_version": "1.0",
                    "agents_used": ["planner", "data_retrieval", "data_processing", "report_generation", "validation"]
                }
            )
            
            return {
                "report_id": report_id,
                "status": "success",
                "result": result,
                "report_path": f"data/reports/report_{report_id}.pdf"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "report_id": report_id if 'report_id' in locals() else None
            }
    
    def get_workflow_status(self) -> Dict[str, Any]:
        """Get current workflow status and state."""
        return {
            "session_id": self.short_term_memory.session_id,
            "workflow_state": self.short_term_memory.get_workflow_state(),
            "context": self.short_term_memory.data["context"]
        }
    
    def cleanup_session(self):
        """Clean up session data and temporary files."""
        self.short_term_memory.clear_expired_data()
        # Additional cleanup logic can be added here
