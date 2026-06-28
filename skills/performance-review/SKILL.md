---
name: performance-review
description: >
  Analyses code changes identified in tmp/code-context-{jiraId}.md
  for performance issues including algorithmic complexity,
  N+1 queries, memory leaks, blocking I/O, and caching opportunities.
  Writes findings to tmp/perf-results-{jiraId}.md.
---

# Skill: Performance Review

> Use in architect mode — read-only

## Precedence

- `.github/copilot-instructions.md` takes full precedence.
- `.github/skills/code-review/SKILL.md` takes precedence.

## Input

- `tmp/code-context-{jiraId}.md`

## Instructions

1. Read the code context.
2. If ≤2 files changed and no repository/database/cache changes exist,
   write a PASS result and stop.
3. For each changed file analyse:
   - Algorithmic complexity
   - N+1 queries
   - Memory leaks
   - Blocking I/O
   - Caching opportunities
4. Do not modify source files.
5. Write results to `tmp/perf-results-{jiraId}.md`.

### Output

```text
# Performance Results: {jiraId}

## Findings

| File | Issue | Severity | Recommendation |

## Overall

Choose exactly one:
- No blockers
- Review recommended
- Blocker found

## Blocker Details

## Status
COMPLETE
```

## Done When

- Every file has been analysed.
- Performance report created.
- High/Critical findings include recommendations.
