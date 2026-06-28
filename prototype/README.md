# URL Shortener Service Prototype

A runnable prototype demonstrating the full workflow of the requirements analysis and task decomposition system for the URL Shortener service.

## Setup Instructions

### Prerequisites
- Python 3.9+
- pip package manager
- Git

### Installation Steps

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

## URL Shortener Demonstration

The prototype includes a complete demonstration of the URL Shortener service requirements:

### Input
```json
{
  "jiraId": "SDLC_1000",
  "requirement": "Build a scalable URL shortener service with APIs, persistence, and analytics.",
  "source": "URL Shortener requirements.txt"
}
```

### Output
The system produces:
- **Task Decomposition**: 15 structured tasks with dependencies
- **Architecture Design**: Component architecture and technology choices
- **Implementation Plan**: Step-by-step execution guide
- **Trade-offs Analysis**: Design decisions with rationale

### Key Features Demonstrated
1. **Requirements Analysis**: Intent interpretation and ambiguity detection
2. **Task Decomposition**: 15 tasks with clear dependencies
3. **Multi-step Orchestration**: 5-session pipeline workflow
4. **Output Validation**: Acceptance criteria for each task

## Project Structure

```
prototype/
├── README.md
├── SETUP.md
├── LIMITATIONS.md
├── requirements.txt
├── src/
│   ├── main.py
│   ├── requirements_processor.py
│   ├── task_decomposer.py
│   └── output_generator.py
├── examples/
│   ├── url-shortener-example.json
│   ├── greenfield-example.json
│   ├── brownfield-example.json
│   ├── ambiguous-example.json
│   └── url-shortener/
│       ├── requirement-analysis.md
│       ├── task-decomposition.md
│       ├── architecture-design.md
│       ├── trade-offs-validation.md
│       └── generated-code/
│           ├── api/
│           ├── service/
│           ├── persistence/
│           └── analytics/
└── tests/
    ├── test_prototype.py
    ├── test_integration.py
    └── test_output_quality.py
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
| Tests failing | Ensure all dependencies are installed |

## Testing

Run the test suite:
```bash
python -m pytest tests/ -v
```

Run specific test files:
```bash
python -m pytest tests/test_prototype.py -v
python -m pytest tests/test_integration.py -v
python -m pytest tests/test_output_quality.py -v
```

## URL Shortener Service Architecture

The prototype demonstrates a scalable URL shortener service with:

- **API Components**: Shortening API, Redirect API, Analytics API
- **Persistence**: PostgreSQL with connection pooling
- **Caching**: Redis for high-performance lookups
- **Analytics**: Async event processing
- **Rate Limiting**: 100 requests per hour per user
- **Performance**: <100ms P99 for redirects, 10,000 RPS throughput

See `examples/url-shortener/` for detailed architecture and implementation plans.
