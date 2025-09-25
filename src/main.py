"""
Main entry point for the Agentic AI Financial Report Generator.
This file orchestrates the CrewAI workflow to generate financial reports.
"""

import os
from dotenv import load_dotenv
from workflows.financial_report_workflow import FinancialReportWorkflow

def main():
    """Main function to run the financial report generation workflow."""
    # Load environment variables
    load_dotenv()
    
    # Initialize and run the workflow
    workflow = FinancialReportWorkflow()
    result = workflow.run()
    
    print("Financial report generation completed!")
    print(f"Report saved to: {result.get('report_path', 'Unknown')}")

if __name__ == "__main__":
    main()
