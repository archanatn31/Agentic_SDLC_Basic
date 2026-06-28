---
name: save-session-context
description: >
  Saves a structured context summary of the current chat session to
  contextDocs/{identifier}.md. Captures key decisions, code changes,
  pipeline progress, open items, and Jira context so the next session
  can resume seamlessly.
  Use when the conversation is getting long, switching Jira tickets,
  or before ending a session.
argument-hint: "Jira ID or descriptive name for the context document"
---

# Skill: Save Session Context

Generates a structured context document and stores it in `contextDocs/`.

## Input
- **identifier**: Jira ID (for example `PRICER-19798`) or descriptive kebab-case name.

## Procedure

### Step 1 – Gather Context
Collect:
- Conversation history
- Pipeline context files (`tmp/*.md`)
- Files changed during the session
- Current `git status` and recent commits

### Step 2 – Generate Context Document

Create `contextDocs/{identifier}.md` containing:

```markdown
# Session Context: {identifier}

**Date:** {YYYY-MM-DD HH:mm}
**Branch:** {current branch}
**Agent Mode:** {mode}

## Objective
...

## Key Decisions
| Decision | Rationale |
|----------|-----------|

## Completed Work

## Code Changes Summary

## Test Status

## Open Items / Next Steps

## Pipeline State

## Context for Next Session
```

### Step 3 – Save Session Memory

Create/update a compact checkpoint pointing to the generated context document.

Report:

> Context saved to `contextDocs/{identifier}.md`

## File Naming

- `contextDocs/PRICER-19798.md`
- `contextDocs/refactor-pricing-strategy.md`

Append a timestamp if a duplicate exists.

## Cleanup

```powershell
Remove-Item -Path contextDocs/*.md -Force
```
