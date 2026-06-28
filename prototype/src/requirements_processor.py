"""
Requirements Processor - Parses and normalizes requirements from input.
"""

from typing import Dict, Any, List
from pathlib import Path


class RequirementsProcessor:
    """Processes raw requirements into structured context."""
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process input requirements into structured context.
        
        Args:
            input_data: Dictionary containing jiraId, requirement, and source
            
        Returns:
            Dictionary with normalized requirements and identified ambiguities
        """
        jira_id = input_data.get("jiraId", "UNKNOWN")
        requirement = input_data.get("requirement", "")
        source = input_data.get("source", "")
        
        # Parse source file if provided
        source_content = ""
        if source and Path(source).exists():
            with open(source, 'r') as f:
                source_content = f.read()
        
        # Analyze intent
        core_intent = self._analyze_intent(requirement, source_content)
        
        # Normalize requirements
        normalized_requirements = self._normalize_requirements(
            requirement, source_content
        )
        
        # Identify ambiguities
        ambiguities = self._identify_ambiguities(requirement, source_content)
        
        return {
            "jiraId": jira_id,
            "source": source,
            "core_intent": core_intent,
            "normalized_requirements": normalized_requirements,
            "ambiguities": ambiguities
        }
    
    def _analyze_intent(self, requirement: str, source_content: str) -> str:
        """Analyze the core intent of the requirement."""
        # Simple intent extraction - in production, would use NLP
        keywords = ["build", "create", "implement", "develop", "design"]
        for keyword in keywords:
            if keyword.lower() in requirement.lower():
                return f"To {keyword} a system that: {requirement}"
        return requirement
    
    def _normalize_requirements(self, requirement: str, source_content: str) -> List[str]:
        """Normalize requirements into clear, testable statements."""
        # Extract requirements from source content if available
        if source_content:
            lines = source_content.split('\n')
            requirements = []
            for line in lines:
                line = line.strip()
                if line and not line.startswith('#') and not line.startswith('-'):
                    if len(line) > 10:  # Filter out short lines
                        requirements.append(line)
            return requirements[:10] if requirements else [requirement]
        return [requirement]
    
    def _identify_ambiguities(self, requirement: str, source_content: str) -> List[Dict[str, str]]:
        """Identify ambiguities in the requirements."""
        ambiguities = []
        
        # Check for vague terms
        vague_terms = ["fast", "scalable", "efficient", "user-friendly", "secure"]
        for term in vague_terms:
            if term in requirement.lower():
                ambiguities.append({
                    "statement": term,
                    "issue": f"No specific metric for '{term}'",
                    "resolution": f"Define measurable criteria for {term}"
                })
        
        # Check for missing authentication
        if "user" in requirement.lower() and "auth" not in requirement.lower():
            ambiguities.append({
                "statement": "users",
                "issue": "No authentication mechanism specified",
                "resolution": "Assume anonymous users with IP-based rate limiting"
            })
        
        return ambiguities
