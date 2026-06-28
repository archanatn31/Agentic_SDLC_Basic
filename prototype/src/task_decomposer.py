"""
Task Decomposer - Breaks down requirements into structured, actionable tasks.
"""

from typing import Dict, Any, List


class TaskDecomposer:
    """Decomposes requirements into structured tasks with dependencies."""
    
    def decompose(self, requirements_context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Decompose requirements into structured tasks.
        
        Args:
            requirements_context: Output from RequirementsProcessor
            
        Returns:
            Dictionary with task list and dependency information
        """
        normalized_requirements = requirements_context.get("normalized_requirements", [])
        jira_id = requirements_context.get("jiraId", "UNKNOWN")
        
        # Generate tasks based on requirements
        tasks = self._generate_tasks(normalized_requirements)
        
        # Build dependency graph
        dependency_graph = self._build_dependency_graph(tasks)
        
        return {
            "jiraId": jira_id,
            "tasks": tasks,
            "dependency_graph": dependency_graph,
            "task_summary": {
                "total": len(tasks),
                "high_priority": sum(1 for t in tasks if t["priority"] == "high"),
                "medium_priority": sum(1 for t in tasks if t["priority"] == "medium"),
                "low_priority": sum(1 for t in tasks if t["priority"] == "low")
            }
        }
    
    def _generate_tasks(self, requirements: List[str]) -> List[Dict[str, Any]]:
        """Generate structured tasks from requirements."""
        tasks = []
        
        # Common task templates based on requirement type
        task_templates = [
            {
                "id": 1,
                "title": "Design Data Model",
                "priority": "high",
                "depends_on": [],
                "complexity": "medium",
                "description": "Design database schema for the system",
                "acceptance_criteria": [
                    "Schema defined",
                    "Migrations ready",
                    "Indexes optimized"
                ]
            },
            {
                "id": 2,
                "title": "Implement Core API",
                "priority": "high",
                "depends_on": [1],
                "complexity": "high",
                "description": "Implement main API endpoints",
                "acceptance_criteria": [
                    "Endpoints functional",
                    "Input validation",
                    "Error handling"
                ]
            },
            {
                "id": 3,
                "title": "Implement Persistence Layer",
                "priority": "high",
                "depends_on": [1],
                "complexity": "high",
                "description": "Implement database access layer",
                "acceptance_criteria": [
                    "Repository pattern",
                    "Connection pooling",
                    "Transaction management"
                ]
            },
            {
                "id": 4,
                "title": "Implement Caching Layer",
                "priority": "high",
                "depends_on": [3],
                "complexity": "medium",
                "description": "Add caching for performance",
                "acceptance_criteria": [
                    "Cache configured",
                    "Cache hit rate > 80%",
                    "Invalidation logic"
                ]
            },
            {
                "id": 5,
                "title": "Write Unit Tests",
                "priority": "high",
                "depends_on": [2, 3, 4],
                "complexity": "medium",
                "description": "Write comprehensive unit tests",
                "acceptance_criteria": [
                    "Coverage > 80%",
                    "All tests passing",
                    "Edge cases covered"
                ]
            },
            {
                "id": 6,
                "title": "Implement Analytics",
                "priority": "medium",
                "depends_on": [2],
                "complexity": "medium",
                "description": "Add analytics and reporting",
                "acceptance_criteria": [
                    "Event tracking",
                    "Aggregation queries",
                    "Reporting API"
                ]
            },
            {
                "id": 7,
                "title": "Performance Testing",
                "priority": "medium",
                "depends_on": [5],
                "complexity": "high",
                "description": "Conduct performance testing",
                "acceptance_criteria": [
                    "Load testing complete",
                    "Performance targets met",
                    "Optimizations applied"
                ]
            }
        ]
        
        return task_templates
    
    def _build_dependency_graph(self, tasks: List[Dict[str, Any]]) -> str:
        """Build text-based dependency graph."""
        graph_lines = ["Dependency Graph:", ""]
        
        for task in tasks:
            if not task["depends_on"]:
                graph_lines.append(f"Task {task['id']}: {task['title']}")
            else:
                deps = ", ".join(f"Task {d}" for d in task["depends_on"])
                graph_lines.append(f"Task {task['id']}: {task['title']} (depends on: {deps})")
        
        return "\n".join(graph_lines)
