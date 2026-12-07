---
name: commit
description:
  Review the target diff, propose commit messages, and create the selected Git
  commits. Use when the user wants to commit changes; pushing and pull request
  creation are separate operations.
---

# Create commits

Determine the current branch, target diff, repository rules, and relevant commit
history. Assign changes to coherent commits while preserving unrelated
working-tree changes.

Use [writing-guide](../writing-guide/SKILL.md) when drafting and reviewing
commit messages.

Choose the main change a maintainer should recognize when scanning commit
history, using the user's confirmed intent and the complete diff. Write a
natural, direct subject around that point. Include only the scope, mechanism, or
conditions needed to identify the main change or follow repository conventions.
Follow repository rules, relevant commit history, and the user's confirmed
terminology for language, granularity, format, and wording. Regenerate messages
from the corrected meaning when the user changes the action, object, or scope.

For each proposed commit, present multiple accurate, natural message options and
mark the recommendation. Options may differ in wording, sentence structure, or a
useful perspective while expressing the same main change. Explain only tradeoffs
that help the user choose. Group options by commit and include scope details
only when needed to understand, split, or authorize the changes. State shared
branch and working-tree information once. Obtain any missing message selections
and commit authorization, reusing approved choices and scope.

After authorization, create the commits and return their IDs and subjects.
Rewrite existing commits only when explicitly requested.

When the user requests a pull request, continue with
[create-pr](../create-pr/SKILL.md) after committing.
