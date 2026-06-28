---
description: Full 5-session TDD pipeline. This prompt is executed only from /dev-pipeline.prompt.md
agent: agent
---

# Dev Pipeline (Full Mode)

Implements the complete development lifecycle across five chat sessions.

This document is a best-effort reconstruction from the screenshots provided.

## Sessions
- Session 1: Planning
- Session 2: Implementation (TDD)
- Session 3: Validation
- Session 4: Ship
- Session 5: Output Generation

## Preconditions

Read:
- tmp/pipeline-context-{jiraId}.md

Extract:
- jiraId
- featureName
- targetBranch
- tokenStatus

Abort if missing.

# Session 1

Run:
- /requirements-analysis
- /code-analysis

Verify:
- tmp/requirements-context-{jiraId}.md
- tmp/code-context-{jiraId}.md

Checkpoint 1:
Prompt user to continue.

# Session 2

Checkout:
feature/{jiraId}-{featureName}

Capture coverage baseline.

Run:
- /unit-tests (RED)
- /implementation (GREEN)

Store:
- tmp/test-results-{jiraId}.md
- tmp/implementation-summary-{jiraId}.md

# Session 3

Run:
- /performance-review
- /code-review
- /acceptance-criteria

Generate:
- tmp/perf-results-{jiraId}.md
- tmp/review-results-{jiraId}.md
- tmp/ac-validation-{jiraId}.md

Checkpoint 2.

# Session 4

Validate required files.

Commit changes.

Create PR.

Store:
- tmp/pr-url-{jiraId}.txt

# Session 5

Run:
- /output-generation

Generate:
- prototype/
- tmp/architecture-overview-{jiraId}.md

Checkpoint 3:
Prompt user to continue.

Pipeline Status Tracker:
- Planning
- Analysis
- Tests
- Implementation
- Review
- Acceptance
- PR Creation
- Output Generation
- Complete

## Status: COMPLETE
