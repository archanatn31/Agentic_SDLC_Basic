"""
Output Generator - Generates structured outputs from task decomposition.
"""

import json
from pathlib import Path
from typing import Dict, Any


class OutputGenerator:
    """Generates structured outputs from task decomposition."""
    
    def generate(self, task_decomposition: Dict[str, Any], output_dir: Path):
        """
        Generate output files from task decomposition.
        
        Args:
            task_decomposition: Output from TaskDecomposer
            output_dir: Directory to store output files
        """
        # Generate JSON output
        self._generate_json(task_decomposition, output_dir)
        
        # Generate Markdown output
        self._generate_markdown(task_decomposition, output_dir)
        
        # Generate orchestration steps
        self._generate_orchestration(task_decomposition, output_dir)
    
    def _generate_json(self, task_decomposition: Dict[str, Any], output_dir: Path):
        """Generate JSON output file."""
        output_file = output_dir / "task_decomposition.json"
        with open(output_file, 'w') as f:
            json.dump(task_decomposition, f, indent=2)
    
    def _generate_markdown(self, task_decomposition: Dict[str, Any], output_dir: Path):
        """Generate Markdown output file."""
        output_file = output_dir / "task_decomposition.md"
        
        lines = [
            f"# Task Decomposition: {task_decomposition['jiraId']}",
            "",
            "## Task Summary",
            f"- Total Tasks: {task_decomposition['task_summary']['total']}",
            f"- High Priority: {task_decomposition['task_summary']['high_priority']}",
            f"- Medium Priority: {task_decomposition['task_summary']['medium_priority']}",
            f"- Low Priority: {task_decomposition['task_summary']['low_priority']}",
            "",
            "## Tasks",
            ""
        ]
        
        for task in task_decomposition['tasks']:
            lines.extend([
                f"### Task {task['id']}: {task['title']}",
                "",
                f"**Priority**: {task['priority'].capitalize()}",
                f"**Depends On**: {', '.join(map(str, task['depends_on'])) if task['depends_on'] else 'None'}",
                f"**Complexity**: {task['complexity'].capitalize()}",
                "",
                f"**Description**: {task['description']}",
                "",
                "**Acceptance Criteria**:",
            ])
            for ac in task['acceptance_criteria']:
                lines.append(f"- [ ] {ac}")
            lines.append("")
        
        lines.extend([
            "## Dependency Graph",
            "",
            task_decomposition['dependency_graph'],
            "",
            "## Status",
            "COMPLETE"
        ])
        
        with open(output_file, 'w') as f:
            f.write('\n'.join(lines))
    
    def _generate_orchestration(self, task_decomposition: Dict[str, Any], output_dir: Path):
        """Generate orchestration steps file."""
        output_file = output_dir / "orchestration_steps.md"
        
        steps = [
            "1. Analyze requirements and identify ambiguities",
            "2. Design data model and architecture",
            "3. Implement persistence layer",
            "4. Implement core API endpoints",
            "5. Implement caching layer",
            "6. Write comprehensive unit tests",
            "7. Implement analytics and reporting",
            "8. Conduct performance testing",
            "9. Validate against acceptance criteria",
            "10. Generate final documentation"
        ]
        
        lines = [
            "# Orchestration Steps",
            "",
            "## Multi-step Orchestration",
            "",
            "The following steps define the execution sequence for the system:",
            ""
        ]
        
        for i, step in enumerate(steps, 1):
            lines.append(f"{i}. {step}")
        
        lines.extend([
            "",
            "## Output Validation",
            "",
            "Each step produces validated outputs:",
            "- Requirements context with normalized requirements",
            "- Task decomposition with dependencies",
            "- Architecture design with technology choices",
            "- Implementation code with tests",
            "- Performance metrics and optimization results",
            "",
            "## Status",
            "COMPLETE"
        ])
        
        with open(output_file, 'w') as f:
            f.write('\n'.join(lines))
