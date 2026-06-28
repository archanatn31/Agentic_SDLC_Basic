"""
Unit tests for the prototype components.
"""

import pytest
from requirements_processor import RequirementsProcessor
from task_decomposer import TaskDecomposer


class TestRequirementsProcessor:
    """Tests for RequirementsProcessor."""
    
    def test_process_basic_input(self):
        """Test processing basic input."""
        processor = RequirementsProcessor()
        input_data = {
            "jiraId": "TEST-001",
            "requirement": "Build a test system",
            "source": ""
        }
        
        result = processor.process(input_data)
        
        assert result["jiraId"] == "TEST-001"
        assert "core_intent" in result
        assert "normalized_requirements" in result
        assert "ambiguities" in result
    
    def test_identify_ambiguities(self):
        """Test ambiguity identification."""
        processor = RequirementsProcessor()
        input_data = {
            "jiraId": "TEST-002",
            "requirement": "Make the system fast and scalable",
            "source": ""
        }
        
        result = processor.process(input_data)
        
        assert len(result["ambiguities"]) > 0
        assert any("fast" in a["statement"].lower() for a in result["ambiguities"])


class TestTaskDecomposer:
    """Tests for TaskDecomposer."""
    
    def test_decompose_tasks(self):
        """Test task decomposition."""
        decomposer = TaskDecomposer()
        requirements_context = {
            "jiraId": "TEST-003",
            "normalized_requirements": ["Build API", "Add database"],
            "ambiguities": []
        }
        
        result = decomposer.decompose(requirements_context)
        
        assert "tasks" in result
        assert len(result["tasks"]) > 0
        assert "dependency_graph" in result
        assert "task_summary" in result
    
    def test_task_structure(self):
        """Test task structure."""
        decomposer = TaskDecomposer()
        requirements_context = {
            "jiraId": "TEST-004",
            "normalized_requirements": ["Build system"],
            "ambiguities": []
        }
        
        result = decomposer.decompose(requirements_context)
        
        for task in result["tasks"]:
            assert "id" in task
            assert "title" in task
            assert "priority" in task
            assert "depends_on" in task
            assert "complexity" in task
            assert "description" in task
            assert "acceptance_criteria" in task
    
    def test_dependency_graph(self):
        """Test dependency graph generation."""
        decomposer = TaskDecomposer()
        requirements_context = {
            "jiraId": "TEST-005",
            "normalized_requirements": ["Build system"],
            "ambiguities": []
        }
        
        result = decomposer.decompose(requirements_context)
        
        assert "Dependency Graph" in result["dependency_graph"]
        assert "Task" in result["dependency_graph"]
