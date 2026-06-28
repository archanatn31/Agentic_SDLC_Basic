---
name: implementation
description: >
  TDD GREEN phase — implements all code changes identified in
  tmp/code-context-{jiraId}.md to make the tests written in the
  Unit Tests (RED) stage pass. Reads the implementation plan from
  code-analysis and applies exactly the listed changes—no more,
  no less. Runs verification tests and writes
  tmp/implementation-summary-{jiraId}.md.
---

# Skill: Implementation (TDD GREEN Phase)

> Use in engineer mode — writes files and runs terminal.

## Precedence

- `.github/copilot-instructions.md` takes full precedence.
- `.github/skills/code-review/SKILL.md` takes precedence.
- Do NOT add comments to code.
- Do NOT implement anything not listed in `tmp/code-context-{jiraId}.md`.

## Input

- `tmp/jira-context-{jiraId}.md`
- `tmp/code-context-{jiraId}.md`

## Scope

- MAY modify files listed under **Files to Modify**
- MAY create files listed under **Files to Create**
- MAY NOT modify any other files
- MAY NOT modify build/config files unless listed
- MAY NOT add comments or Javadocs

## Step 1: Read the Plan

Read both input files and produce an implementation plan containing:
- Files to modify
- Files to create
- Patterns to follow
- Risk areas

If running standalone, ask the developer to confirm the plan before proceeding.

## Step 2: Implement Changes

For every file:
- Read current source.
- Apply only the requested change.
- Follow existing patterns.
- Make no unrelated edits.
- Do not add comments.

## Step 3: Verify GREEN

Run:

```bash
mvn clean verify -Dtest=<ChangedTests> -Djacoco.skip.instrument=false -Denforcer.skip=true
```

If successful:
- Update `tmp/test-results-{jiraId}.md`
- Mark implemented ACs as PASS
- Mark UI-only items as SKIP

If failed:
- Fix production code only.
- Retry targeted tests.

## Step 4: Coverage

Run:

```bash
.github/scripts/check-coverage.sh "{jiraId}"
```

Use generated coverage report. Never create it manually.

## Step 5

Verify all pending test results have been updated.

## Step 6

Write:

`tmp/implementation-summary-{jiraId}.md`

using:

```text
# Implementation Summary: {jiraId}

## Change Summary

## Changes Made

| Action | File | Lines | Change |

## Patterns Followed

## ACs Covered

## Tests
PASS

## Coverage
PASS

## Notes

## Status
COMPLETE
```

## If Stuck

- Stop after two failures.
- Switch to Ask mode.
- Report exact error.

## Done When

- All requested files implemented.
- `mvn verify` passes.
- Implementation summary written.
- No comments added.
