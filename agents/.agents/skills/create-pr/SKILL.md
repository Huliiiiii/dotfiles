---
name: create-pr
description:
  Commit pending changes for the task, push the source branch, and open a pull
  request. Default to an empty body or only necessary
  issue-closing references.
---

# Create a pull request

Determine the source branch, target branch, push remote URL, and complete diff
and commit range against the target branch. Follow repository rules and consult
recent merged PRs for title conventions. Prefer the GitHub connector or plugin
over the `gh` CLI.

A request to open a pull request authorizes committing the changes for the
current task, creating the source branch if needed, pushing it, and opening the
pull request. If any of those changes are uncommitted, use
[commit](../commit/SKILL.md) to commit them. Leave unrelated changes out.

For a single-commit pull request, use the commit subject as its title unless the
user or a repository rule requires a different title. For a multi-commit pull
request, derive the title from the complete diff and confirmed terminology.

## Body

Create the pull request with an empty body by default. When the user or
confirmed task context establishes that the pull request fully resolves an
issue, include only the necessary closing lines, such as `Closes #123`.

When the user explicitly requests a body or supplies text, preserve supplied
wording and include only information supported by the diff or user context that
reviewers need. Apply any repository template within this requested body,
retaining only sections with necessary content.

## Execution

Push the source branch when needed, create the pull request, and return its URL.
Use a normal push; use `--force-with-lease` only for an explicitly authorized
remote branch rewrite, and never use `--force`.
