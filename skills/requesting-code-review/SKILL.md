---
name: requesting-code-review
description: Use when completing tasks, implementing major features, or before merging to verify work meets requirements
---

# Requesting code review

Dispatch a code-reviewer subagent to catch issues before they cascade.

**Core principle:** Review early, review often.

## When to request review

**Mandatory:**
- After each task in subagent-driven development
- After completing a major feature
- Before asking the user to advance the target bookmark or submit externally

**Optional but valuable:**
- When stuck (fresh perspective)
- Before refactoring (baseline check)
- After fixing a complex bug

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

- **Final feature and ad-hoc reviews:** fan out the filled prompt through `council` (all three default providers, read-only, fresh context, in parallel) and synthesise the findings into one round verdict. Use a single reviewer only if the user explicitly asks for one or accepts fewer providers after `council` reports unavailability.
- **Per-task SDD reviews:** dispatch one fresh task reviewer under `subagent-driven-development` and `working-with-subagents`.

Use absolute paths. Expand `$DOCS_ROOT`, `$projectName` and `~` before dispatch; reviewers do not inherit your environment. See `../shared/docs-root.md` for docs-root rules.

**3. Act on feedback:**
- Communicate disagreements directly, using implementer or reviewer evidence as needed.
- Fix genuine code defects and any failing project tests, then re-review the smallest scope that proves resolution until clean. Escalate actual blockers; under a formal plan the five-round cap in `../subagent-driven-development/review-handling.md` ends the loop by putting the open findings to the user.
- Unrelated refactoring or feature additions require user agreement, not merely a review finding.
- Return reviews in responses, not forced files.

## Example

```
[Just completed Task 2: Add verification function]

[Dispatch code-reviewer subagent]
  DESCRIPTION: Added verifyIndex() and repairIndex() with 4 issue types
  PLAN_REFERENCE: Task 2 from `/abs/path/to/docs/<projectName>/plans/<slug>.md`
  JJ_BOUNDARY: @

[Subagent returns]:
  Strengths: Clean architecture, real tests
  Issues:
    Important: Missing progress indicators
    Minor: Magic number (100) for reporting interval
  Assessment: Ready with fixes

You: [Have the implementer add progress indicators]

[Dispatch code-reviewer again to verify fix]
  DESCRIPTION: Verification of progress indicators
  PLAN_REFERENCE: Task 2 from `/abs/path/to/docs/<projectName>/plans/<slug>.md`
  FIX_REVIEW_SCOPE:
    - Verify progress indicators report completed and total work
    - Review only:
      - src/index-verifier.ts
      - src/index-repairer.ts
      - tests/index-verifier.test.ts
    - Confirm the relevant test command passes

[Subagent returns]:
  Strengths: Progress indicators now show completed and total work
  Issues: Minor: Magic number remains (acceptable)
  Assessment: Ready to proceed

[Continue to Task 3]
```

## Integration with workflows

- **`subagent-driven-development`:** review after each task and follow SDD task-acceptance rules.
- **`finishing-development`:** owns final review after inline execution and before asking the user to advance the target bookmark or submit externally.
- **Ad-hoc work:** review before asking the user to advance the target bookmark or submit externally, or when stuck.

## Red flags

- Never skip review because "it's simple", skip re-review after fixes, ignore Critical issues, bypass task or final acceptance rules, or proceed without verifying fixes worked.
- Never argue with valid technical feedback. If a reviewer is wrong, push back with technical reasoning, code, or tests; ask for clarification when evidence remains insufficient.
