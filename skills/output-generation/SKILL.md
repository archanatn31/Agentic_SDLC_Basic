---
name: output-generation
description: >
  Generates comprehensive deliverables including a working prototype and
  architecture overview. Creates runnable systems demonstrating full workflow,
  accepts requirements and produces structured engineering output, and documents
  system components, execution model, and key design decisions.
context: fork
tools:
  - read
  - search
  - edit
  - vscode
---

# Skill: Output Generation

> Use in engineer mode — creates files and documentation

## Precedence

- `.github/copilot-instructions.md` takes full precedence.
- Use `PRICER-` prefix for Jira ID examples.

## Input

- `{jiraId}`: Jira ticket ID for output file naming
- `{requirementsContext}`: Path to `tmp/requirements-context-{jiraId}.md`
- `{codeContext}`: Path to `tmp/code-context-{jiraId}.md` (optional)

## Instructions

### 1. Working Prototype

Create a runnable system that demonstrates the full workflow:

- **Requirement Input**: Accepts requirements in structured format
- **Structured Output**: Produces clear engineering artifacts
- **URL Shortener Use Case**: Must include this as a concrete example

Create the prototype with the following structure:

```
prototype/
├── README.md
├── src/
│   ├── main.py (or main entry point)
│   ├── requirements_processor.py
│   ├── task_decomposer.py
│   └── output_generator.py
├── examples/
│   └── url-shortener-example.json
├── tests/
│   └── test_prototype.py
└── requirements.txt
```

**Prototype Requirements**:
- Runnable with clear setup instructions
- Accepts requirements via CLI or file input
- Outputs structured engineering tasks and dependencies
- Includes URL shortener example with:
  - Input: URL shortening requirements
  - Output: Decomposed tasks, architecture suggestions, implementation plan
- Basic test coverage for core functionality

### 2. Architecture Overview

Create comprehensive architecture documentation in `tmp/architecture-overview-{jiraId}.md`:

```markdown
# Architecture Overview: {jiraId}

## System Components

### Agents
| Agent | Role | Responsibilities |
|-------|------|------------------|
| {Agent Name} | {Role} | {Key responsibilities} |

### Tools
| Tool | Purpose | Integration Points |
|------|---------|-------------------|
| {Tool Name} | {Purpose} | {Where used} |

### Orchestration
{Description of how components are coordinated}

## Execution Model

### Control Flow
```mermaid
graph TD
    A[Input Requirements] --> B[Requirements Analysis]
    B --> C[Task Decomposition]
    C --> D[Output Generation]
    D --> E[Structured Artifacts]
```

### Workflow Steps
1. **Requirements Ingestion**: How requirements are accepted
2. **Analysis Phase**: Intent interpretation and ambiguity detection
3. **Decomposition Phase**: Breaking down into actionable tasks
4. **Generation Phase**: Producing structured outputs
5. **Validation Phase**: Ensuring output quality

## Key Technical Decisions

### Design Decisions
| Decision | Rationale | Alternatives Considered |
|----------|-----------|-------------------------|
| {Decision} | {Why this approach} | {Other options} |

### Technology Choices
| Component | Technology | Justification |
|-----------|------------|---------------|
| {Component} | {Tech stack} | {Why chosen} |

### Architecture Patterns
- {Pattern 1}: {Description and usage}
- {Pattern 2}: {Description and usage}

## Data Flow

### Input Format
{Specification of expected input structure}

### Output Format
{Specification of generated output structure}

### State Management
{How state is maintained across workflow steps}

## Integration Points

### External Systems
- {System 1}: {Integration details}
- {System 2}: {Integration details}

### Internal Modules
- {Module 1}: {Interface and responsibilities}
- {Module 2}: {Interface and responsibilities}

## Scalability Considerations

### Current Limitations
- {Limitation 1}
- {Limitation 2}

### Future Enhancements
- {Enhancement 1}
- {Enhancement 2}

## Status
COMPLETE
```

### 3. Example Scenarios

Create `prototype/examples/` with three comprehensive examples:

#### 3.1 Greenfield Requirement Example
**Input**: New system with no existing codebase

**Example**: "Build a user authentication system with login, registration, and password reset"

**Demonstrate**:
- Task decomposition with clear dependencies
- Multi-step orchestration from analysis to implementation
- Output validation with acceptance criteria

**Output Structure**:
```json
{
  "type": "greenfield",
  "requirement": "User authentication system",
  "tasks": [
    {"id": 1, "title": "Design data models", "depends_on": [], "priority": "high"},
    {"id": 2, "title": "Implement registration API", "depends_on": [1], "priority": "high"},
    {"id": 3, "title": "Implement login API", "depends_on": [1], "priority": "high"},
    {"id": 4, "title": "Implement password reset", "depends_on": [2, 3], "priority": "medium"}
  ],
  "orchestration_steps": [
    "Analyze requirements",
    "Design architecture",
    "Implement core components",
    "Write tests",
    "Validate outputs"
  ],
  "validation": {
    "acceptance_criteria": ["All APIs functional", "Tests passing", "Security validated"],
    "output_quality": "High"
  }
}
```

#### 3.2 Brownfield Requirement Example
**Input**: Enhancement to existing system

**Example**: "Add OAuth 2.0 authentication to existing user management system"

**Demonstrate**:
- Task decomposition considering existing code
- Integration points with current system
- Backward compatibility considerations
- Output validation against existing functionality

**Output Structure**:
```json
{
  "type": "brownfield",
  "requirement": "Add OAuth 2.0 to existing system",
  "existing_context": "User management system v1.0",
  "tasks": [
    {"id": 1, "title": "Analyze existing auth implementation", "depends_on": [], "priority": "high"},
    {"id": 2, "title": "Design OAuth integration layer", "depends_on": [1], "priority": "high"},
    {"id": 3, "title": "Implement OAuth provider", "depends_on": [2], "priority": "high"},
    {"id": 4, "title": "Migrate existing users", "depends_on": [3], "priority": "medium"},
    {"id": 5, "title": "Ensure backward compatibility", "depends_on": [3, 4], "priority": "high"}
  ],
  "orchestration_steps": [
    "Analyze existing codebase",
    "Design integration strategy",
    "Implement OAuth layer",
    "Migrate data",
    "Test backward compatibility",
    "Validate integration"
  ],
  "validation": {
    "acceptance_criteria": ["OAuth functional", "Existing auth still works", "No data loss"],
    "output_quality": "High",
    "integration_points": ["User API", "Session management", "Database"]
  }
}
```

#### 3.3 Ambiguous Requirement Example
**Input**: Unclear or incomplete requirements

**Example**: "Make the system faster"

**Demonstrate**:
- Identification of ambiguities
- Clarification questions and assumptions
- Task decomposition with multiple possible approaches
- Output validation with risk assessment

**Output Structure**:
```json
{
  "type": "ambiguous",
  "requirement": "Make the system faster",
  "ambiguities": [
    {"statement": "faster", "issue": "No metric specified", "resolution": "Assume 50% latency reduction"},
    {"statement": "the system", "issue": "Which component?", "resolution": "Focus on API endpoints"}
  ],
  "tasks": [
    {"id": 1, "title": "Profile current performance", "depends_on": [], "priority": "high"},
    {"id": 2, "title": "Identify bottlenecks", "depends_on": [1], "priority": "high"},
    {"id": 3, "title": "Implement caching", "depends_on": [2], "priority": "medium", "assumption": "Caching will help"},
    {"id": 4, "title": "Optimize database queries", "depends_on": [2], "priority": "high"},
    {"id": 5, "title": "Validate 50% improvement", "depends_on": [3, 4], "priority": "high"}
  ],
  "orchestration_steps": [
    "Identify ambiguities",
    "Make assumptions explicit",
    "Profile system",
    "Implement optimizations",
    "Validate against assumptions",
    "Document trade-offs"
  ],
  "validation": {
    "acceptance_criteria": ["50% latency reduction achieved", "No regressions"],
    "output_quality": "Medium",
    "risks": ["Assumption may be wrong", "Optimization may not meet target"]
  }
}
```

### 4. Setup Instructions

Create `prototype/SETUP.md` with clear, step-by-step instructions:

```markdown
# Setup Instructions

## Prerequisites
- Python 3.9+
- pip package manager
- Git

## Installation Steps

1. Clone the repository
```bash
git clone <repository-url>
cd prototype
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Verify installation
```bash
python -m pytest tests/ -v
```

## Running the System

### Basic Usage
```bash
python src/main.py --input examples/url-shortener-example.json
```

### Running Examples
```bash
# Greenfield example
python src/main.py --input examples/greenfield-example.json

# Brownfield example
python src/main.py --input examples/brownfield-example.json

# Ambiguous example
python src/main.py --input examples/ambiguous-example.json
```

### Custom Input
```bash
python src/main.py --input path/to/your-requirement.json
```

## Evaluation

1. Run all examples
2. Verify output structure matches expected format
3. Check task decomposition quality
4. Validate orchestration steps
5. Review output validation criteria

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | Run `pip install -r requirements.txt` |
| JSON parsing error | Validate input JSON format |
| Output incomplete | Check logs for errors |
```

### 5. Testing Approach

Create `tests/` directory with comprehensive test coverage:

#### 5.1 Correctness Validation

**Unit Tests** (`tests/test_prototype.py`):
- Test requirement parsing
- Test task decomposition logic
- Test dependency resolution
- Test output generation
- Test ambiguity detection

**Integration Tests** (`tests/test_integration.py`):
- Test end-to-end workflow
- Test example scenarios
- Test URL shortener mandatory use case
- Test error handling

**Output Quality Tests** (`tests/test_output_quality.py`):
- Validate output structure
- Check task completeness
- Verify dependency correctness
- Assess orchestration logic
- Validate acceptance criteria

#### 5.2 Known Limitations and Trade-offs

Document in `prototype/LIMITATIONS.md`:

```markdown
# Known Limitations and Trade-offs

## Limitations

1. **Requirement Complexity**: System handles moderate complexity well but may struggle with highly interconnected requirements
2. **Ambiguity Resolution**: Assumes reasonable defaults when ambiguities cannot be resolved
3. **Task Granularity**: May produce tasks that are too coarse or too fine depending on requirement style
4. **Dependency Detection**: Limited ability to detect implicit dependencies
5. **Output Validation**: Quality assessment is heuristic-based, not guaranteed

## Trade-offs

| Aspect | Chosen Approach | Trade-off |
|--------|----------------|-----------|
| Task Decomposition | Hierarchical breakdown | May miss cross-cutting concerns |
| Dependency Resolution | Explicit dependencies only | Implicit dependencies not captured |
| Ambiguity Handling | Make assumptions explicit | Assumptions may be incorrect |
| Output Format | Structured JSON | Less human-readable than natural language |
| Validation | Heuristic-based checks | Not a substitute for human review |

## Mitigation Strategies

1. Human review of all generated outputs
2. Iterative refinement of ambiguous requirements
3. Manual adjustment of task granularity as needed
4. Cross-validation with domain experts
5. Continuous improvement of heuristics based on feedback
```

### 6. Mandatory Use Case: URL Shortener Service

Create comprehensive demonstration in `prototype/examples/url-shortener-complete.json`:

**Requirement**:
```
"Build a scalable URL shortener service with APIs, persistence, and analytics."
```

**System Must**:
1. Analyze and decompose the requirement
2. Design the architecture
3. Generate code, APIs, and tests
4. Provide trade-offs and a validation strategy

**Implementation**:

Create `prototype/examples/url-shortener/` with:

```
url-shortener/
├── requirement-analysis.md
├── task-decomposition.md
├── architecture-design.md
├── generated-code/
│   ├── api/
│   ├── service/
│   ├── persistence/
│   └── analytics/
├── tests/
│   ├── unit/
│   └── integration/
└── trade-offs-validation.md
```

**6.1 Requirement Analysis** (`requirement-analysis.md`):
- Core intent: URL shortening with scalability
- Functional requirements: Shorten, redirect, analytics
- Non-functional requirements: Scalability, persistence
- Ambiguities: None identified

**6.2 Task Decomposition** (`task-decomposition.md`):
```markdown
## Task Decomposition: URL Shortener

### Task 1: Design Data Model
- Priority: High
- Depends on: None
- AC: Schema defined, migrations ready

### Task 2: Implement Shortening API
- Priority: High
- Depends on: Task 1
- AC: Accepts URL, returns short code

### Task 3: Implement Redirect API
- Priority: High
- Depends on: Task 1, Task 2
- AC: Redirects to original URL

### Task 4: Implement Persistence Layer
- Priority: High
- Depends on: Task 1
- AC: Stores/retrieves URLs reliably

### Task 5: Implement Analytics
- Priority: Medium
- Depends on: Task 2, Task 3, Task 4
- AC: Tracks clicks, timestamps

### Task 6: Implement Caching
- Priority: Medium
- Depends on: Task 4
- AC: Reduces database load

### Task 7: Add Rate Limiting
- Priority: Medium
- Depends on: Task 2
- AC: Prevents abuse
```

**6.3 Architecture Design** (`architecture-design.md`):
- Components: API Gateway, Shortener Service, Database, Cache, Analytics
- Technology: REST APIs, PostgreSQL, Redis, Prometheus
- Scalability: Horizontal scaling, caching, database sharding

**6.4 Generated Code** (`generated-code/`):
- API endpoints: POST /shorten, GET /{code}
- Service layer: Business logic for shortening/redirecting
- Persistence: Database models and repositories
- Analytics: Click tracking and reporting

**6.5 Tests** (`tests/`):
- Unit tests for each component
- Integration tests for API endpoints
- Performance tests for scalability validation

**6.6 Trade-offs and Validation** (`trade-offs-validation.md`):
```markdown
## Trade-offs

| Decision | Rationale | Trade-off |
|----------|-----------|-----------|
| Base62 encoding | Compact, URL-safe | Limited to 62^7 combinations |
| Redis caching | Fast lookups | Additional infrastructure |
| PostgreSQL persistence | Reliable, ACID | Slower than NoSQL for writes |
| Async analytics | Non-blocking | Eventual consistency |

## Validation Strategy

1. **Functional Validation**:
   - All tests passing
   - API contract compliance
   - Analytics accuracy

2. **Performance Validation**:
   - <100ms p95 for shortening
   - <50ms p95 for redirect
   - 10k+ requests/second

3. **Scalability Validation**:
   - Horizontal scaling tested
   - Cache hit rate >80%
   - Database connection pooling

4. **Reliability Validation**:
   - 99.9% uptime target
   - Graceful degradation
   - Data backup/restore
```

## Done When

- `prototype/` directory exists with runnable code
- Prototype can be executed and produces structured output
- URL shortener example is included and working
- `tmp/architecture-overview-{jiraId}.md` exists with all sections
- Architecture document includes components, execution model, and design decisions
- Prototype has basic test coverage
- README includes clear setup and usage instructions
