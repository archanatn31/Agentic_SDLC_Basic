---
name: code-review
description: >
  Reviews code changes for quality, security, SOLID principles, and
  project conventions. Reads tmp/code-context-{jiraId}.md for the list
  of changed files. Writes structured findings to
  tmp/review-results-{jiraId}.md.
  Use when reviewing code changes during the pipeline or standalone.
---

# Skill: Code Review

> Use in architect mode — read-only.

## Precedence

- `.github/copilot-instructions.md` takes full precedence.
- Do NOT propose adding comments of any kind to code.

## Input

Attach before running:

- `tmp/code-context-{jiraId}.md`
- Jira ID: `{jiraId}`

## Instructions

1. Read `tmp/code-context-{jiraId}.md`.
2. Read `tmp/diff-{jiraId}.txt` if present and review only changed lines where possible.
3. Review every changed section against all review standards below.
4. Classify each finding using the Severity Classification.
5. Do NOT modify files.
6. Write results to `tmp/review-results-{jiraId}.md`.

## Output Format

```text
# Code Review Results: {jiraId}

## Findings
(per-finding list grouped by section)

## Summary
| Priority | Finding |
|----------|---------|
| Critical | ... |
| High | ... |

## Overall
Choose exactly one:
- ✅ No blockers
- ⚠ Review recommended
- ❌ Blocker found

## Blocker Details
[List critical/high findings or "None"]

## Status: COMPLETE
```

## Done When

- Every file has been reviewed.
- `tmp/review-results-{jiraId}.md` written.
- Critical and High findings include suggested fixes.

---

# Code Review Standards

## Severity Classification

| Severity | Meaning | Merge |
|----------|---------|-------|
| Critical | Security, data loss, production blocker | Block |
| High | SOLID violations, missing tests, dead code | Block |
| Medium | Minor design / JDK issues | Fix before merge |
| Low | Style / formatting | Advisory |

## 1. Code Quality Standards

Review for:
- Performance
- Readability
- Testability
- Maintainability
- Reusability
- Modularity
- Cohesion
- Low coupling
- Consistency
- Design patterns
- Security
- Size limits

## 2. Reactive Pipeline

- No blocking calls (`block()`, `blockFirst()`, `blockLast()`)
- No `Thread.sleep()`
- Prefer `Mono` / `Flux`
- Use `StepVerifier` in tests

## 3. Error Handling

- Use reactive error handling.
- Domain-specific exceptions.
- No swallowed exceptions.
- Meaningful logging.

## 4. Null Safety

- Prefer `Optional`.
- Avoid returning `null`.
- Validate constructor parameters.

## 5. Test Coverage

- New logic requires tests.
- Existing tests must continue passing.
- Prefer JUnit 5 + Mockito.
- Include happy path, edge cases, error paths.

## 6. Refactoring & Cleanup

- Remove unused imports.
- Remove dead code.
- Remove duplicate logic.
- Keep changes focused.

## 7. Modern JDK 21

- Prefer records.
- Use sealed classes where appropriate.
- Pattern matching.
- Switch expressions.
- Text blocks.
- Stream.toList().
- Optional improvements.
- Use `var` appropriately.

## 8. DRY

- No duplicated logic.
- Shared constants.
- Shared reactive helpers.
- Shared test fixtures.

## 9. No Comments

- No inline comments.
- No block comments.
- No TODO/FIXME.
- Prefer self-documenting code.

## 10. SOLID

### SRP
- One reason to change.

### OCP
- Prefer Strategy / Factory / Builder over conditionals.

### LSP
- Preserve substitutability.

### ISP
- Small focused interfaces.

### DIP
- Constructor injection.
- Depend on abstractions.
- Avoid `new` for Spring-managed collaborators.

## Pipeline Output

```text
# Review Results: [JIRA-ID]

## From code-review/SKILL.md
[All findings]

## Additional Security Findings
| File | Category | Severity | Line | Issue | Fix |

## Overall
✅ Approved
⚠ Approved with comments
❌ Changes required
```

> Do not flag missing comments or Javadoc. The no-comments policy takes precedence.
