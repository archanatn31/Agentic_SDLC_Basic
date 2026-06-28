---
name: unit-tests
description: >
  TDD RED phase – writes unit and integration tests BEFORE production
  code exists. Uses tmp/code-context-{jiraId}.md and
  tmp/jira-context-{jiraId}.md for expected interfaces and acceptance
  criteria. Does not run tests or commit. Writes
  tmp/test-results-{jiraId}.md with PENDING status.
---

# Skill: Unit Tests (TDD RED Phase)

> Use in engineer mode – writes files only.

## Precedence
- .github/copilot-instructions.md takes precedence
- .github/skills/code-review/SKILL.md takes precedence

## Input
- tmp/jira-context-{jiraId}.md
- tmp/code-context-{jiraId}.md

## Scope
- May modify corresponding test files
- May create *Test.java, *.test.ts, *.spec.ts
- Must not modify production code or build configuration

## Instructions
1. Read Jira context and code context.
2. For each file:
   - Update existing tests or create new ones.
   - Prefer JUnit 5.
   - Migrate JUnit 4 imports/assertions where needed.
   - Cover happy path, edge cases, error cases.
   - Add at least one test per acceptance criterion.
3. Follow Arrange-Act-Assert.
4. Use MockitoExtension, @Mock, @InjectMocks when appropriate.
5. Do NOT run mvn test or commit.
6. Write `tmp/test-results-{jiraId}.md`.

## Output Format

```markdown
# Test Results: {jiraId}

## Status
PENDING – tests written, awaiting Implementation (GREEN)

## Tests Added

| Test File | Test Name | AC Covered |
|-----------|-----------|------------|

## AC Coverage

| AC | Test Exists | Status |
|----|-------------|--------|

## Status: COMPLETE
```

## Done When
- Every acceptance criterion has at least one test.
- Test files are saved only.
- No production code modified.
- No comments added to test files.
- test-results file written with PENDING status.
