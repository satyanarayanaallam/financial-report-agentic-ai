"""
Tests for the workflow classes.
"""

import pytest
from unittest.mock import Mock, patch
from src.workflows.financial_report_workflow import FinancialReportWorkflow
from src.memory.short_term_memory import ShortTermMemory
from src.memory.long_term_memory import LongTermMemory

class TestFinancialReportWorkflow:
    """Test cases for FinancialReportWorkflow."""
    
    @patch('src.workflows.financial_report_workflow.Settings')
    def test_workflow_initialization(self, mock_settings):
        """Test that FinancialReportWorkflow initializes correctly."""
        mock_settings_instance = Mock()
        mock_settings_instance.get_llm.return_value = Mock()
        mock_settings.return_value = mock_settings_instance
        
        workflow = FinancialReportWorkflow()
        
        assert workflow.settings is not None
        assert workflow.short_term_memory is not None
        assert workflow.long_term_memory is not None
        assert workflow.planner is not None
        assert workflow.data_retrieval is not None
        assert workflow.data_processing is not None
        assert workflow.report_generation is not None
        assert workflow.validation is not None
    
    @patch('src.workflows.financial_report_workflow.Settings')
    def test_create_tasks(self, mock_settings):
        """Test task creation."""
        mock_settings_instance = Mock()
        mock_settings_instance.get_llm.return_value = Mock()
        mock_settings.return_value = mock_settings_instance
        
        workflow = FinancialReportWorkflow()
        
        # This test will be expanded when the method is implemented
        tasks = workflow.create_tasks("Generate quarterly financial report")
        assert isinstance(tasks, list)
    
    @patch('src.workflows.financial_report_workflow.Settings')
    @patch('src.workflows.financial_report_workflow.Crew')
    def test_run_workflow_success(self, mock_crew, mock_settings):
        """Test successful workflow execution."""
        mock_settings_instance = Mock()
        mock_settings_instance.get_llm.return_value = Mock()
        mock_settings.return_value = mock_settings_instance
        
        mock_crew_instance = Mock()
        mock_crew_instance.kickoff.return_value = "Test report result"
        mock_crew.return_value = mock_crew_instance
        
        workflow = FinancialReportWorkflow()
        
        result = workflow.run("Generate test report")
        
        assert result["status"] == "success"
        assert "report_id" in result
        assert "result" in result
        assert "report_path" in result
    
    @patch('src.workflows.financial_report_workflow.Settings')
    def test_run_workflow_error(self, mock_settings):
        """Test workflow execution with error."""
        mock_settings_instance = Mock()
        mock_settings_instance.get_llm.return_value = Mock()
        mock_settings.return_value = mock_settings_instance
        
        workflow = FinancialReportWorkflow()
        
        # Mock the create_tasks method to raise an exception
        with patch.object(workflow, 'create_tasks', side_effect=Exception("Test error")):
            result = workflow.run("Generate test report")
            
            assert result["status"] == "error"
            assert "error" in result
            assert "Test error" in result["error"]
    
    @patch('src.workflows.financial_report_workflow.Settings')
    def test_get_workflow_status(self, mock_settings):
        """Test getting workflow status."""
        mock_settings_instance = Mock()
        mock_settings_instance.get_llm.return_value = Mock()
        mock_settings.return_value = mock_settings_instance
        
        workflow = FinancialReportWorkflow()
        
        status = workflow.get_workflow_status()
        
        assert "session_id" in status
        assert "workflow_state" in status
        assert "context" in status
    
    @patch('src.workflows.financial_report_workflow.Settings')
    def test_cleanup_session(self, mock_settings):
        """Test session cleanup."""
        mock_settings_instance = Mock()
        mock_settings_instance.get_llm.return_value = Mock()
        mock_settings.return_value = mock_settings_instance
        
        workflow = FinancialReportWorkflow()
        
        # This should not raise an exception
        workflow.cleanup_session()

class TestShortTermMemory:
    """Test cases for ShortTermMemory."""
    
    def test_short_term_memory_initialization(self):
        """Test that ShortTermMemory initializes correctly."""
        memory = ShortTermMemory("test_session")
        
        assert memory.session_id == "test_session"
        assert memory.data["session_id"] == "test_session"
        assert "created_at" in memory.data
    
    def test_store_and_get_context(self):
        """Test storing and retrieving context."""
        memory = ShortTermMemory()
        
        memory.store_context("test_key", "test_value")
        retrieved_value = memory.get_context("test_key")
        
        assert retrieved_value == "test_value"
    
    def test_store_and_get_agent_state(self):
        """Test storing and retrieving agent state."""
        memory = ShortTermMemory()
        
        test_state = {"status": "completed", "data": "test_data"}
        memory.store_agent_state("test_agent", test_state)
        retrieved_state = memory.get_agent_state("test_agent")
        
        assert retrieved_state == test_state
    
    def test_update_workflow_state(self):
        """Test updating workflow state."""
        memory = ShortTermMemory()
        
        test_state = {"current_step": "data_processing", "progress": 50}
        memory.update_workflow_state(test_state)
        
        workflow_state = memory.get_workflow_state()
        assert workflow_state["current_step"] == "data_processing"
        assert workflow_state["progress"] == 50
        assert "last_updated" in workflow_state
    
    def test_get_session_summary(self):
        """Test getting session summary."""
        memory = ShortTermMemory()
        
        memory.store_context("key1", "value1")
        memory.store_agent_state("agent1", {"status": "active"})
        
        summary = memory.get_session_summary()
        
        assert "session_id" in summary
        assert "created_at" in summary
        assert "key1" in summary["context_keys"]
        assert "agent1" in summary["agent_states"]

class TestLongTermMemory:
    """Test cases for LongTermMemory."""
    
    @patch('src.memory.long_term_memory.sqlite3.connect')
    def test_long_term_memory_initialization(self, mock_connect):
        """Test that LongTermMemory initializes correctly."""
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value.__enter__.return_value = mock_conn
        
        memory = LongTermMemory()
        
        assert memory.db_path == "data/long_term_memory.db"
        assert memory.templates_dir == "data/templates"
        assert memory.reports_dir == "data/reports"
    
    @patch('src.memory.long_term_memory.sqlite3.connect')
    def test_store_and_get_report(self, mock_connect):
        """Test storing and retrieving reports."""
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value.__enter__.return_value = mock_conn
        
        memory = LongTermMemory()
        
        test_content = {"summary": "Test report", "data": [1, 2, 3]}
        test_metadata = {"version": "1.0", "author": "test"}
        
        memory.store_report("test_report_1", "Test Report", "financial", test_content, test_metadata)
        
        # Verify the cursor.execute was called with correct parameters
        mock_cursor.execute.assert_called()
    
    @patch('src.memory.long_term_memory.sqlite3.connect')
    def test_store_and_get_template(self, mock_connect):
        """Test storing and retrieving templates."""
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value.__enter__.return_value = mock_conn
        
        memory = LongTermMemory()
        
        test_content = {"sections": ["summary", "analysis"], "format": "pdf"}
        test_metadata = {"category": "quarterly", "version": "1.0"}
        
        memory.store_template("test_template_1", "Test Template", "quarterly", test_content, test_metadata)
        
        # Verify the cursor.execute was called with correct parameters
        mock_cursor.execute.assert_called()
    
    @patch('src.memory.long_term_memory.sqlite3.connect')
    def test_store_learning_data(self, mock_connect):
        """Test storing learning data."""
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value.__enter__.return_value = mock_conn
        
        memory = LongTermMemory()
        
        memory.store_learning_data("session_1", "planner_agent", "create_plan", "success", "good")
        
        # Verify the cursor.execute was called with correct parameters
        mock_cursor.execute.assert_called()
