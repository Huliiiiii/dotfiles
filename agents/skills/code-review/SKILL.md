---
name: code-review
description: "Code review on three separate axes: correctness against the request, repo standards and efficiency, and reuse and simplicity. Every finding needs a location, proof, and a fix, ranked P0 to P2. Use when the user asks to review, simplify, or clean up a diff, branch, commit, or PR. Reports by default and edits only when asked. Not for visual polish, layout, or interface copy."
license: MIT
metadata:
  author: cuvii
  version: "0.2.0"
---

# Code Review

Review a change on three separate axes and report only what you can prove. Stick to problems the diff introduces or makes worse.

Visual polish, layout, copy, and screen-level UX are out of scope.

## 1. Pick the Mode

- **Report** (default): list verified findings. Never edit files.
- **Simplify**, when asked to simplify or clean up: change only code the diff touches, keep its behavior, then run the checks again.
- **Fix**, when asked to fix issues: fix the bugs and broken contracts, name every behavior change, then run the checks again.

## 2. Prepare

1. **Pin the diff.** Use the scope the user named. Otherwise find the base branch (`origin/HEAD`, then `main` or `master`) and include committed (`<base>...HEAD`), staged, unstaged, and untracked files. Skip lockfiles and generated files.
2. **Find the intent.** Read the request, PR description, commit messages, and any linked issue or spec. If there is none, state the intent you infer in one or two sentences.
3. **Read the repo's rules.** Check `AGENTS.md`, `CLAUDE.md`, and how sibling files do the same thing. Repo rules override this skill. **If the diff touches `.ts` or `.tsx` files**, read `references/react-ts.md`.
4. **Run the checks the repo already has**: type check, lint, and the tests that cover the changed files. Do not download tools the repo does not use.

## 3. Review Three Axes

Keep the axes apart, so a tidy diff does not hide a bug and a bug does not end the review early.

- **Axis 1, Spec and Correctness**: requirement gaps, logic bugs, race conditions, stale closures, broken invariants, missing error recovery or rollback, unvalidated data at runtime boundaries, security holes, and leaked secrets.
- **Axis 2, Standards and Efficiency**: broken repo conventions, imports that cross a module boundary, state or cache with the wrong owner, and wasted work in algorithms or renders. Flag an unstable prop or callback only when it reaches a memoized child, a large list, or an effect dependency.
- **Axis 3, Reuse and Simplicity**: code the repo already has, duplicated logic, wrappers with one caller that add nothing, nesting that early returns would flatten, dead code, comments that repeat the code, and memoization with no measured reason. A reuse finding must cite the existing file path and symbol.

For more than 3 files or 150 changed lines, give each axis its own read-only subagent with the diff, the intent, and the repo's rules. Otherwise, or without subagents, go through the axes one at a time.

## 4. Prove Every Finding

- Read the callers and the surrounding code before you report anything.
- Give a `file:line` plus the concrete failure or call site. Drop the finding if you cannot.
- Drop formatting that tools already enforce.
- Merge findings that share a root cause. When axes 2 and 3 disagree, pick one recommendation.

## 5. Rank the Findings

| Severity | Meaning |
| --- | --- |
| P0 | Data loss, crash, security hole or leaked secret, or a broken core requirement |
| P1 | Real bug, broken contract, or a proven architecture or performance violation |
| P2 | Small simplification or optional cleanup |

Any P0 or P1 makes the verdict `Block`. P2 alone never blocks.

## 6. Edit Only in Simplify or Fix Mode

Stay inside the diff. After the edits, run the checks from section 2 again and revert any edit that breaks one of them.

## 7. Report Format

1. **Intent**: one or two sentences on what was reviewed, and against which request.
2. **One table per axis**, sorted from P0 to P2. Write `No issues found.` for a clean axis.

| Severity | Location | Finding and proof | Fix |
| --- | --- | --- | --- |
| P0 | `src/notes/delete.ts:18` | Deletes by ID without checking the owner, so any signed-in user can delete any note | Add `ownerId: user.id` to the query |

3. **Applied changes**, in Simplify and Fix modes only: the edits, and the findings left for a person to decide.
4. **Verification**: the commands you ran and their results, or why you skipped them.
5. **Verdict**: `Pass` or `Block` for axes 1 and 2. For axis 3, `Clean`, `Can simplify`, `Simplified`, or `Partial`.
