---
name: requesting-code-review
description: Use when completing tasks, implementing major features, or before merging to verify work meets requirements
---

# Requesting code review

Use [review selection](../shared/review.md) to identify the boundary, reviewer count and evidence. `finishing-development` owns completion. A direct request for review returns findings to the caller.

## How to request

**1. Bound the review scope:**

Every review request must name the smallest accurate jj boundary:

- **Task in progress:** Use the supplied `@-..@` package.
- **Completed task:** Review a supplied completed change ID when needed, not as an immutable base snapshot.
- **Final feature:** Use the recorded run-base commit through the feature bookmark.
- **Pending final fix:** Use run base through `@`.
- **File list fallback:** Use an exact file list only when the change boundary is unavailable or misleading.

Assume task workflows create reliable jj changes. Do not ask the reviewer to infer scope from full session history.

Reuse reviews of unchanged code and requirements. Use `verification-before-completion` for test evidence.

Before a final feature or ad-hoc completion review, complete the [verification maintenance gate](../shared/verification-maintenance.md). Include its result and all maintenance edits in the review boundary. Intermediate task reviews do not trigger this gate.

**2. Dispatch reviewer(s):**

Fill the template at `code-reviewer.md`, supplying `CODE_PRINCIPLES` as absolute skill paths and the decisions they bear on, or None.

Supply the selected reviewer with the description, applicable requirements or plan, diff boundary, checks and any named risk evidence. For council pass the same filled prompt to each member. For a delegated task use the [task prompt](../subagent-driven-development/task-reviewer-prompt.md), extracted brief, reported concerns and task diff without parent-plan lookup. Follow [delegation bounds](../using-skills/SKILL.md).

Use absolute paths. Expand `$DOCS_ROOT`, `$projectName` and `~` before dispatch; reviewers do not inherit your environment. See `../shared/docs-root.md` for docs-root rules.

**3. Act on feedback:**
- Communicate disagreements directly, using implementer or reviewer evidence as needed.
- Fix genuine code defects and any failing project tests, then re-review the smallest scope that proves resolution until clean. Escalate actual blockers; under a formal plan the five-round cap in `../subagent-driven-development/review-handling.md` ends the loop by putting the open findings to the user.
- Unrelated refactoring or feature additions require user agreement, not merely a review finding.
- Return reviews in responses, not forced files.

## Example

A cancellation must stop an owned write before returning. Supply that requirement and the pending change as `JJ_BOUNDARY: @`. The reviewer cites `index-conversations:1-31` where cancellation returns early. Verify the defect and require joining the write. A proposed progress indicator is outside scope.

For `FIX_REVIEW_SCOPE`, supply the changed cancellation path and tests. Ask whether the owned write has stopped before return, ordinary completion still succeeds and the fix introduced any defect. Keep unresolved findings open until verified.
