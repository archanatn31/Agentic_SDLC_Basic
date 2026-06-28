
This guide covers two ways to interact with the project:

1. **Agentic Pipeline** - Demonstrates the framework (for assignment evaluation)
2. **URL Shortener Prototype** - Standalone application (for testing)


## Option 1: Running the Agentic Pipeline

This demonstrates the complete agentic system that transforms requirements into engineering outputs.

### Prerequisites
- An agentic environment (like Cascade) that supports skill execution
- A requirements document (e.g., `URL Shortener requirements.txt`)

### Step 1: Prepare Input

Create or use an existing requirements document. Example:


### Step 2: Run the Pipeline

In your agentic environment, execute:

### Step 3: Provide Inputs


### Step 4: Review Outputs

The pipeline will generate files in:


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



### Step 1: Install Dependencies



### Step 2: Set Up Database



### Step 3: Set Environment Variables



### Step 4: Initialize Database


### Step 5: Start Redis


### Step 6: Run the Application


### Step 7: Test the API

**Create a short URL:**


**Redirect to original URL:**


**Get analytics:**


## Option 3: Running the Prototype Demo Script

The prototype includes a demo script that demonstrates the workflow without requiring database/Redis.

### Step 1: Run Demo


### Step 2: Review Outputs



## Next Steps

1. **For Assignment Evaluation**: Focus on Option 1 (Agentic Pipeline) to demonstrate the framework
2. **For Testing**: Use Option 2 (URL Shortener Prototype) to verify the implementation
3. **For Quick Demo**: Use Option 3 (Demo Script) to see the workflow without infrastructure

