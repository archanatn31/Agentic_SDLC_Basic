"""
Integration tests for end-to-end workflows.
"""

import pytest
import json
from pathlib import Path
from requirements_processor import RequirementsProcessor
from task_decomposer import TaskDecomposer
from output_generator import OutputGenerator


class TestIntegration:
    """Integration tests for the complete workflow."""
    
    def test_end_to_end_workflow(self, tmp_path):
        """Test complete end-to-end workflow."""
        # Setup
        input_data = {
            "jiraId": "INT-001",
            "requirement": "Build a scalable URL shortener service",
            "source": ""
        }
        
        # Process requirements
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        # Decompose tasks
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        # Generate output
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        # Verify outputs
        assert (tmp_path / "task_decomposition.json").exists()
        assert (tmp_path / "task_decomposition.md").exists()
        assert (tmp_path / "orchestration_steps.md").exists()
    
    def test_url_shortener_example(self, tmp_path):
        """Test URL shortener specific example."""
        input_data = {
            "jiraId": "SDLC_1000",
            "requirement": "Build a scalable URL shortener service with APIs, persistence, and analytics.",
            "source": "URL Shortener requirements.txt"
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        # Verify JSON output structure
        json_file = tmp_path / "task_decomposition.json"
        with open(json_file, 'r') as f:
            output = json.load(f)
        
        assert output["jiraId"] == "SDLC_1000"
        assert len(output["tasks"]) > 0
        assert output["task_summary"]["total"] > 0
    
    def test_greenfield_example(self, tmp_path):
        """Test greenfield requirement example."""
        input_data = {
            "jiraId": "AUTH-1001",
            "requirement": "Build a user authentication system with login, registration, and password reset",
            "source": ""
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        assert (tmp_path / "task_decomposition.md").exists()
    
    def test_brownfield_example(self, tmp_path):
        """Test brownfield requirement example."""
        input_data = {
            "jiraId": "OAUTH-1002",
            "requirement": "Add OAuth 2.0 authentication to existing user management system",
            "source": "",
            "existing_context": "User management system v1.0"
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        assert (tmp_path / "task_decomposition.md").exists()
    
    def test_ambiguous_example(self, tmp_path):
        """Test ambiguous requirement example."""
        input_data = {
            "jiraId": "PERF-1003",
            "requirement": "Make the system faster",
            "source": ""
        }
        
        processor = RequirementsProcessor()
        requirements_context = processor.process(input_data)
        
        # Should identify ambiguities
        assert len(requirements_context["ambiguities"]) > 0
        
        decomposer = TaskDecomposer()
        task_decomposition = decomposer.decompose(requirements_context)
        
        generator = OutputGenerator()
        generator.generate(task_decomposition, tmp_path)
        
        assert (tmp_path / "task_decomposition.md").exists()
