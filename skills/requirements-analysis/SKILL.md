---
name: requirements-analysis
description: >
  Analyzes requirements from documents or notes. Interprets intent, identifies
  ambiguities, normalizes requirements into clear engineering problems, and
  decomposes high-level requirements into structured, actionable tasks with
  dependencies and execution sequence. Writes structured output to
  tmp/requirements-context-{jiraId}.md for downstream pipeline stages.
context: fork
tools:
  - read
  - search
---

# Skill: Requirements Analysis

> Use in architect mode — read-only

## Precedence

- `.github/copilot-instructions.md` takes full precedence.
- Use `PRICER-` prefix for Jira ID examples.

## Input

- `{jiraId}`: Jira ticket ID for output file naming
- `{source}`: Document path or notes text containing requirements

## Instructions

### 1. Requirement Understanding

Analyze the input source and:

- **Interpret Intent**: Identify the core business problem and user needs
- **Identify Ambiguities**: Flag unclear, incomplete, or conflicting requirements
- **Normalize Requirements**: Convert informal language into clear, testable engineering statements

For each ambiguity found, document:
- The ambiguous statement
- Why it's ambiguous
- Suggested clarification or assumption

### 2. Task Decomposition

Break down the normalized requirements into:

- **Structured Tasks**: Each task should be specific, measurable, and implementable
- **Dependencies**: Identify which tasks must complete before others can start
- **Execution Sequence**: Define the optimal order for implementation

Use the following format for tasks:

```markdown
## Task {N}: {Task Title}

**Priority**: High/Medium/Low
**Depends On**: Task {X}, Task {Y}
**Estimated Complexity**: Low/Medium/High

**Description**: Clear description of what needs to be done

**Acceptance Criteria**:
- [ ] Specific, testable criteria
- [ ] Another criterion

**Technical Notes**: Any relevant technical considerations
```

### 3. Output Structure

Write `tmp/requirements-context-{jiraId}.md` using:

```markdown
# Requirements Context: {jiraId}

## Source
{Document path or notes summary}

## Requirement Understanding

### Core Intent
{Summary of the business problem and user needs}

### Normalized Requirements
1. {Clear, testable requirement statement}
2. {Another requirement}

### Identified Ambiguities
| Ambiguity | Issue | Suggested Resolution |
|-----------|-------|----------------------|
| {Statement} | {Why unclear} | {Suggested fix} |

## Task Decomposition

### Task Summary
- Total Tasks: {N}
- High Priority: {X}
- Medium Priority: {Y}
- Low Priority: {Z}

### Task List

{Include all tasks with the format from Step 2}

### Dependency Graph
{Text-based representation or Mermaid diagram showing task dependencies}

## Status
COMPLETE
```

## Done When

- `tmp/requirements-context-{jiraId}.md` exists
- All ambiguities are documented with suggested resolutions
- Tasks are structured with clear descriptions and acceptance criteria
- Dependencies are explicitly defined for each task
- Execution sequence is logically ordered
