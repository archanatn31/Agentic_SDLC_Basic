"""
Output quality tests for validating generated outputs.
"""

import pytest
import json
from pathlib import Path


class TestOutputQuality:
    """Tests for output quality validation."""
    
    def test_json_output_structure(self, tmp_path):
        """Test JSON output has correct structure."""
        from requirements_processor import RequirementsProcessor
        from task_decomposer import TaskDecomposer
        from output_generator import OutputGenerator
        
        input_data = {
            "jiraId": "QUAL-001",
            "requirement": "Build a test system",
            "source": ""
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        json_file = tmp_path / "task_decomposition.json"
        with open(json_file, 'r') as f:
            output = json.load(f)
        
        # Validate structure
        assert "jiraId" in output
        assert "tasks" in output
        assert "dependency_graph" in output
        assert "task_summary" in output
        
        # Validate task summary
        assert "total" in output["task_summary"]
        assert "high_priority" in output["task_summary"]
        assert "medium_priority" in output["task_summary"]
        assert "low_priority" in output["task_summary"]
    
    def test_task_completeness(self, tmp_path):
        """Test tasks have all required fields."""
        from requirements_processor import RequirementsProcessor
        from task_decomposer import TaskDecomposer
        from output_generator import OutputGenerator
        
        input_data = {
            "jiraId": "QUAL-002",
            "requirement": "Build a test system",
            "source": ""
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        for task in task_decomposition["tasks"]:
            assert "id" in task
            assert "title" in task
            assert "priority" in task
            assert task["priority"] in ["high", "medium", "low"]
            assert "depends_on" in task
            assert isinstance(task["depends_on"], list)
            assert "complexity" in task
            assert task["complexity"] in ["low", "medium", "high"]
            assert "description" in task
            assert "acceptance_criteria" in task
            assert isinstance(task["acceptance_criteria"], list)
    
    def test_dependency_correctness(self, tmp_path):
        """Test dependency references are valid."""
        from requirements_processor import RequirementsProcessor
        from task_decomposer import TaskDecomposer
        from output_generator import OutputGenerator
        
        input_data = {
            "jiraId": "QUAL-003",
            "requirement": "Build a test system",
            "source": ""
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        task_ids = {task["id"] for task in task_decomposition["tasks"]}
        
        for task in task_decomposition["tasks"]:
            for dep_id in task["depends_on"]:
                assert dep_id in task_ids, f"Task {task['id']} depends on non-existent task {dep_id}"
    
    def test_markdown_output_format(self, tmp_path):
        """Test Markdown output has correct format."""
        from requirements_processor import RequirementsProcessor
        from task_decomposer import TaskDecomposer
        from output_generator import OutputGenerator
        
        input_data = {
            "jiraId": "QUAL-004",
            "requirement": "Build a test system",
            "source": ""
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        md_file = tmp_path / "task_decomposition.md"
        with open(md_file, 'r') as f:
            content = f.read()
        
        # Validate Markdown structure
        assert "# Task Decomposition" in content
        assert "## Task Summary" in content
        assert "## Tasks" in content
        assert "## Dependency Graph" in content
        assert "## Status" in content
        assert "COMPLETE" in content
    
    def test_orchestration_steps(self, tmp_path):
        """Test orchestration steps are generated."""
        from requirements_processor import RequirementsProcessor
        from task_decomposer import TaskDecomposer
        from output_generator import OutputGenerator
        
        input_data = {
            "jiraId": "QUAL-005",
            "requirement": "Build a test system",
            "source": ""
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        orchestration_file = tmp_path / "orchestration_steps.md"
        with open(orchestration_file, 'r') as f:
            content = f.read()
        
        # Validate orchestration structure
        assert "# Orchestration Steps" in content
        assert "## Multi-step Orchestration" in content
        assert "## Output Validation" in content
        assert "## Status" in content
