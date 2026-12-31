---
name: commit
description:
  Always follow the user's personal Git commit preferences and full workflow.
  Use to plan, split, create, or amend commits and to draft or revise messages.
  This includes message-only requests and commits for pull requests.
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

Use feedback to reassess the intended action, object, scope, and level of detail.
If the candidates describe only part of the change, revise the focus to capture
the whole change. Preserve confirmed choices and regenerate the candidates from
the corrected meaning.

By default, ask the user to choose a message for each new commit and each
amendment that changes the message. A request to commit or open a pull request
does not authorize you to choose the message. Drafting or revising a message
alone does not authorize any Git writes.

Use a message the user has specified or approved without asking again. If the
user delegates the choice or waives selection, follow that instruction. Skip
selection when amending a commit without changing its message.

For all remaining choices, present the candidates together in the final reply
of the turn and wait for the user's selection. Never include candidates in
progress updates or use a question tool to request the choice.

State shared branch and working-tree information once. For multiple commits,
give each commit a numbered heading that summarizes its change. For a single
commit, you may omit the heading.

Describe each commit's change in free-form prose before its table. Adapt the
length and structure to the change. Include scope details only when needed to
understand, split, or authorize the changes.

For each message still to be chosen, list three candidates in a two-column
Markdown table.
Put the option labels A, B, and C in the first column and the corresponding
messages in inline code in the second. Clearly mark the recommended option
and bold its label.

Write accurate, natural alternatives that express the same main change.
Vary the wording, sentence structure, or perspective. Explain only tradeoffs
that help the user choose.

When asked to commit, obtain any missing authorization and reuse approved
choices and scope.

After authorization, create the commits and return their IDs and subjects.
Rewrite existing commits only when explicitly requested.

When the user requests a pull request, continue with
[create-pr](../create-pr/SKILL.md) after committing.
