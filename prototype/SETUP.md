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
