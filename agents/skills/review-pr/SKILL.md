---
name: review-pr
description: Check out a pull request's source branch and review its changes against its actual target branch. Use when asked to review a pull request by URL or number.
---

# Review a pull request

## Identify the PR

Resolve the supplied URL or number to the PR's source and target repositories,
branches, and commit SHAs. For GitHub, prefer the connector or plugin. Use `gh`
if unavailable. Confirm the attached repository matches the PR's target or
source repository. If the PR or repository cannot be identified, ask for the
missing URL or checkout.

## Check out the source branch

Match remotes by the verified repository identity. Fetch the source branch from
the verified source repository, which may be a fork. Identify the matching local
branch or choose a name for a new branch from the fetched source. If that local
branch name belongs to another upstream, choose a distinct name for the PR's
local tracking branch and preserve the existing upstream.

Before creating or switching branches or fast-forwarding an existing branch,
check whether local changes would be overwritten or matching the PR would
require dropping local commits or rewriting history. If so, stop and explain
the conflict. Do not stash, reset, or force-switch to make the checkout succeed.

Once these checks pass, switch to the matching local branch or create one from
the fetched source. Set its upstream to the PR's source branch. Fast-forward an
existing branch only when safe, and confirm `HEAD` matches the PR's source commit.

## Review the verified revisions

Use the hosting service's PR diff for the verified source and target revisions.
If unavailable, compare the verified source commit with the merge base of the
verified target and source commits (`git diff <target-sha>...<source-sha>`), never
with an assumed default branch.

Follow affected call sites and tests in the checked-out revision. If unrelated
local edits carried across the switch, read the affected files from the verified
commit to keep the review confined to the PR's changes. Review for introduced
defects, regressions, and missing coverage for behavior that could break. Do not
run code from an untrusted PR without the user's approval.

## Report in the current conversation

List actionable findings by severity. For each, give the file and line, the
condition that triggers the problem, and the impact. If there are no findings,
say so and note any checks not run that limit confidence.

Leave the source branch checked out. Do not edit the PR's code, post comments,
submit a review, push, or merge unless the user separately asks.
