---
name: pr-creation
description: >
  Raises a pull request via Bitbucket REST API after validating
  branch naming and PR title conventions. Triggers PRGenie review.
  Reads AC validation from tmp/ac-validation-{jiraId}.md before proceeding.
  Writes PR URL and ID to tmp/pr-url-{jiraId}.txt and
  tmp/pr-id-{jiraId}.txt.
---

# Skill: PR Creation

> Use in engineer mode — runs terminal

## Pre-condition

`tmp/ac-validation-{jiraId}.md` must show **READY FOR PR**.

## Precedence

- `.github/copilot-instructions.md`
- Branch: `feature/{jiraId}-{featureName}`
- PR title: `{jiraId}: {PR_DESCRIPTION}`

## Inputs

- `tmp/pipeline-context-{jiraId}.md`
- `tmp/ac-validation-{jiraId}.md`
- `tmp/jira-context-{jiraId}.md`

## Workflow

1. Read the PR description from the Jira context.
2. Verify AC validation has passed.
3. Verify or checkout the feature branch.
4. Confirm `git status` is clean.
5. Push pending pipeline context updates.
6. Verify `BITBUCKET_TOKEN`.
7. Run `.github/scripts/create-pr.sh`.
8. If the script fails, retry once, then fall back to manual PR creation.
9. Read:
   - `tmp/pr-url-{jiraId}.txt`
   - `tmp/pr-id-{jiraId}.txt`
10. Confirm the PRGenie prompt file exists.

## Done When

- PR URL file exists.
- PR ID file exists.
- PRGenie prompt verified.

## Output

```text
# PR Created: {jiraId}

| Item | Detail |
|------|--------|
| PR Title | {jiraId}: PR_DESCRIPTION |
| Source Branch | feature/{jiraId}-{featureName} |
| Target Branch | {targetBranch} |
| PR URL | tmp/pr-url-{jiraId}.txt |
| PR ID | tmp/pr-id-{jiraId}.txt |
```
