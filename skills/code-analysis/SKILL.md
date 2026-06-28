---
name: code-analysis
description: >
  Searches the codebase using @workspace and Bitbucket skill to
  identify all files and changes required for a Jira ticket.
  Reads tmp/jira-context-{jiraId}.md for ticket context.
  Writes structured impact analysis to tmp/code-context-{jiraId}.md.
  Use when you need to understand what code needs to change
  before writing any code.
context: fork
---

# Skill: Code Analysis

> ⚠ Use in architect mode — read-only.

## Precedence

- `.github/copilot-instructions.md` takes full precedence.
- `.github/skills/code-review/SKILL.md` takes full precedence.
- Do NOT propose adding comments of any kind to code.

## Input

Attach context before running:

- `tmp/jira-context-{jiraId}.md`
- Jira ID: `{jiraId}`

## Instructions

1. Read `tmp/jira-context-{jiraId}.md`.
2. Use `@workspace` to locate referenced components.
3. Read relevant source sections.
4. Identify:
   - Files to modify (path, line range, reason)
   - Files to create
   - Existing patterns to follow
   - Dependencies/APIs affected
   - Risk areas
5. Do NOT modify any files.
6. Do NOT propose comments.
7. Write output to `tmp/code-context-{jiraId}.md`.

## Output Format

```text
# Code Context: {jiraId}

## Files to Modify
| File | Lines | Reason |
|------|------|--------|
| src/... | 45-89 | ... |

## Files to Create
| File | Purpose |
|------|---------|
| src/... | ... |

## Patterns to Follow
- [file]: [pattern]

## Risk Areas
- [file]: [risk or None]

## Dependencies Affected
- [dependency/API]: [impact or None]

## Key Code Snippets

### src/path/to/File.java (lines X-Y)

```java
// paste current code here
```

## Complexity Estimate

| Metric | Estimate | Notes |
|--------|----------|-------|
| Story Points | derived from internal assessment | assumptions + risks |
| T-Shirt Size | derived from story points | rationale |

### Complexity Mapping

- 0-2 SP = S
- 3-5 SP = M
- 6-8 SP = L
- 9-13 SP = XL
- Above 13 SP: candidate for story split

## Status: COMPLETE
```

## Done When

- `tmp/code-context-{jiraId}.md` exists.
- Every file has path, line range and reason.
- Each file includes a key code snippet.
- Risks are listed or "None".
- Complexity contains Story Points and T-Shirt Size.
- Assumptions and risks are documented.
