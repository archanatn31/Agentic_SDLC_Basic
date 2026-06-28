# Quick Start Guide

This guide covers two ways to interact with the project:

1. **Agentic Pipeline** - Demonstrates the framework (for assignment evaluation)
2. **URL Shortener Prototype** - Standalone application (for testing)

---

## Option 1: Running the Agentic Pipeline

This demonstrates the complete agentic system that transforms requirements into engineering outputs.

### Prerequisites
- An agentic environment (like Cascade) that supports skill execution
- A requirements document (e.g., `URL Shortener requirements.txt`)

### Step 1: Prepare Input

Create or use an existing requirements document. Example:

```bash
# Your requirements document path
/URL_Shortener_requirements.txt
```

### Step 2: Run the Pipeline

In your agentic environment, execute:

```
/dev-pipeline-full
```

### Step 3: Provide Inputs

When prompted, provide:
- **jiraId**: `SDLC_1000` (or your ticket ID)
- **featureName**: `url-shortener`
- **targetBranch**: `main`
- **tokenStatus**: `valid` (or your auth status)
- **source**: Path to your requirements document

### Step 4: Review Outputs

The pipeline will generate files in:

**tmp/ directory:**
- `tmp/requirements-context-SDLC_1000.md` - Requirement analysis
- `tmp/code-context-SDLC_1000.md` - Code analysis (for brownfield)
- `tmp/architecture-overview-SDLC_1000.md` - Architecture documentation

**prototype/ directory:**
- `prototype/README.md` - Prototype overview
- `prototype/SETUP.md` - Setup instructions
- `prototype/LIMITATIONS.md` - Known limitations
- `prototype/examples/` - Example scenarios
- `prototype/generated-code/` - Generated implementation

### Step 5: Checkpoints

The pipeline has 5 sessions with checkpoints. You'll be prompted to continue after each:

1. **Session 1**: Planning (requirements + code analysis)
2. **Session 2**: Implementation (TDD)
3. **Session 3**: Validation (performance + code review)
4. **Session 4**: Ship (commit + PR)
5. **Session 5**: Output Generation (prototype + architecture)

---

## Option 2: Running the URL Shortener Prototype

This runs the actual URL shortener as a standalone application.

### Prerequisites
- Python 3.9+
- PostgreSQL 14+
- Redis 7+
- pip package manager

### Step 1: Install Dependencies

```bash
cd prototype
pip install -r requirements.txt
```

### Step 2: Set Up Database

```bash
# Create PostgreSQL database
createdb urlshortener

# Or using psql
psql -U postgres
CREATE DATABASE urlshortener;
\q
```

### Step 3: Set Environment Variables

Create a `.env` file in `prototype/generated-code/`:

```bash
DATABASE_URL=postgresql://postgres:password@localhost:5432/urlshortener
REDIS_HOST=localhost
REDIS_PORT=6379
```

### Step 4: Initialize Database

```bash
cd prototype/generated-code
python -c "from persistence.database import init_db; init_db()"
```

### Step 5: Start Redis

```bash
# Windows
redis-server

# Linux/Mac
redis-server
```

### Step 6: Run the Application

```bash
cd prototype/generated-code/api
python main.py
```

Or using uvicorn:

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`

### Step 7: Test the API

**Create a short URL:**
```bash
curl -X POST http://localhost:8000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/very-long-url"}'
```

Response:
```json
{
  "short_url": "https://short.ly/abc123",
  "short_code": "abc123",
  "original_url": "https://example.com/very-long-url",
  "created_at": "2024-01-01T00:00:00Z",
  "expiration_date": null,
  "custom_alias": null
}
```

**Redirect to original URL:**
```bash
curl http://localhost:8000/abc123
```
This will return a 302 redirect to the original URL.

**Get analytics:**
```bash
curl http://localhost:8000/analytics/abc123
```

**Health check:**
```bash
curl http://localhost:8000/health
```

### Step 8: Run Tests

```bash
cd prototype/generated-code
pytest tests/ -v
```

---

## Option 3: Running the Prototype Demo Script

The prototype includes a demo script that demonstrates the workflow without requiring database/Redis.

### Step 1: Run Demo

```bash
cd prototype/src
python main.py --jiraId SDLC_1000 --source "../../URL Shortener requirements.txt"
```

### Step 2: Review Outputs

The demo will generate:
- `tmp/requirements-context-SDLC_1000.md`
- `tmp/task-decomposition-SDLC_1000.json`
- `tmp/task-decomposition-SDLC_1000.md`
- `tmp/orchestration-steps-SDLC_1000.md`

---

## Troubleshooting

### Database Connection Issues
```bash
# Check PostgreSQL is running
pg_isready

# Check connection string format
# Format: postgresql://username:password@host:port/database
```

### Redis Connection Issues
```bash
# Check Redis is running
redis-cli ping

# Should return: PONG
```

### Import Errors
```bash
# Ensure you're in the correct directory
cd prototype/generated-code

# Install dependencies
pip install -r ../requirements.txt
```

### Port Already in Use
```bash
# Change port in uvicorn command
uvicorn api.main:app --host 0.0.0.0 --port 8001
```

---

## API Documentation

Once the application is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

These provide interactive API documentation with try-it-out buttons.

---

## Example Scenarios

### Greenfield Example
```bash
cd prototype/src
python main.py \
  --jiraId AUTH-1001 \
  --requirement "Build a user authentication system with login, registration, and password reset"
```

### Brownfield Example
```bash
cd prototype/src
python main.py \
  --jiraId OAUTH-1002 \
  --requirement "Add OAuth 2.0 authentication to existing user management system" \
  --existingContext "User management system v1.0"
```

### Ambiguous Example
```bash
cd prototype/src
python main.py \
  --jiraId PERF-1003 \
  --requirement "Make the system faster"
```

---

## Next Steps

1. **For Assignment Evaluation**: Focus on Option 1 (Agentic Pipeline) to demonstrate the framework
2. **For Testing**: Use Option 2 (URL Shortener Prototype) to verify the implementation
3. **For Quick Demo**: Use Option 3 (Demo Script) to see the workflow without infrastructure

---

## Support

If you encounter issues:
1. Check the logs in the terminal
2. Review `prototype/SETUP.md` for detailed setup instructions
3. Review `prototype/LIMITATIONS.md` for known limitations
4. Check database and Redis connectivity
