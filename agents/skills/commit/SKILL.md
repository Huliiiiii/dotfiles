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

For each commit, start with what the user wants to accomplish. Check the full
diff to determine what the commit actually achieves. Write a natural, direct
subject that conveys that overall change to a maintainer scanning the history.

Distinguish the change itself from how it was implemented, how it shows up
in a particular case, and the benefits it brings. Keep specific names,
mechanisms, scope, or conditions in the subject when they define the change
or distinguish it from similar changes. Use the body, when needed, to explain
the rationale, constraints, or consequences. Include implementation details
only when they help explain those points.

Follow repository rules, relevant commit history, and the user's confirmed
terminology for language, granularity, format, and wording.

When the user says the options focus too much on details, revisit the goal
of the commit and reconsider which action and object best express the overall
change. If the revised options still focus on the same narrow aspect after
removing details, choose a different focus and redraft them.
When the user corrects the action, object, or scope, regenerate the messages
from the corrected meaning.

State shared branch and working-tree information once. For multiple commits,
give each commit a numbered heading that summarizes its change. For a single
commit, you may omit the heading.

Describe each commit's change in free-form prose before its table. Adapt the
length and structure to the change. Include scope details only when needed to
understand, split, or authorize the changes.

For each commit, list three candidates in a two-column Markdown table.
Put the option labels A, B, and C in the first column and the corresponding
messages in inline code in the second. Clearly mark the recommended option
and bold its label.

Write accurate, natural alternatives that express the same main change.
Vary the wording, sentence structure, or perspective. Explain only tradeoffs
that help the user choose.

If the user still needs to choose a commit message, list the options in
the chat reply and wait for their selection. Do not use a question tool
for commit messages.
Obtain any missing commit authorization and reuse approved choices and scope.

After authorization, create the commits and return their IDs and subjects.
Rewrite existing commits only when explicitly requested.

When the user requests a pull request, continue with
[create-pr](../create-pr/SKILL.md) after committing.
