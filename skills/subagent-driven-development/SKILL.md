---
name: subagent-driven-development
description: Use when executing an implementation plan through task subagents, because the user chose delegated execution or agreed to it for sizeable, independent tasks
---

# Subagent-driven development

Use a fresh implementer per task. Follow [delegation bounds](../using-skills/SKILL.md) and [review selection](../shared/review.md). The controller inspects every task against its brief before acceptance.

The approved design is the source of truth. Follow the plan; ask before adding behaviour or architecture. Execute authorised tasks without routine continuation prompts.

Rule on conflicts, ambiguities and reviewer findings that the approved design settles. Record each [decision](../shared/execution.md#progress-and-decisions). A ruling never adds behaviour. Ask the user about anything the design leaves open, about a `BLOCKED` you cannot resolve, and at the fix cap.

## Dispatch

Keep implementation serial in a shared working copy. Independent read-only work may run concurrently. Only the controller performs VCS operations.

Every implementer, fixer, and task-reviewer dispatch includes:

- the complete task, common plan requirements, required code and interfaces;
- scope, writable paths, necessary tools and exclusions;
- relevant baseline commands, results and elapsed times;
- the task-scoped context boundary from the prompt template.

Supply this context directly or by reference when a file is useful. `bash <skill dir>/scripts/task-brief PLAN_FILE N` (run from any directory; paths are absolute) extracts common plan requirements and the selected task, ignoring headings inside code blocks. The last task's brief stops at the next plan-level heading. Read the sections after it before the first dispatch: supply any constraint, non-goal, contract or amendment that binds a task with that task's brief, and run any gate at the point it names. Closing checks wait for [finish](../shared/execution.md#finish). Check handoff completeness before dispatch. Further delegation requires controller permission.

## Start or resume

Use [formal execution](../shared/execution.md) for start, progress, acceptance and finish. On interruption follow [recovery](recovery.md) first.

## Task loop

1. Mark the next task `in progress` and keep its undescribed `@` directly above the feature bookmark.
2. Dispatch a fresh implementer using [implementer-prompt.md](implementer-prompt.md).
3. Resolve `NEEDS_CONTEXT` and `BLOCKED` before proceeding. For `DONE_WITH_CONCERNS`, address the concerns explicitly. Read [review-handling.md](review-handling.md) for each non-`DONE` status or finding.
4. Inspect the actual diff against the brief. Verify integrated evidence, filling gaps. For any defect follow [review handling](review-handling.md) and verify the repair before acceptance.
5. When the user requests review or a named uncertainty could invalidate dependent work, send the extracted brief, response, concerns and diff with [task-reviewer-prompt.md](task-reviewer-prompt.md) to the selected reviewer(s). Require both spec compliance and code quality. Verify and re-review fixes. Otherwise record inspection and checks only.
6. Follow [task acceptance](../shared/execution.md#accept-one-task) after checks and required verdicts pass.

## Review handoffs

Task reviews cover `@-` through `@`; the final review covers the run base through the feature bookmark, or through `@` while fixes are uncommitted.

Supply the diff directly, or use `bash <skill dir>/scripts/review-package -R <working copy> BASE HEAD` when a file helps; run it by its absolute path from any directory, and on the 1337-skills repository itself always pass `-R` or supply the diff directly. Supply requirements and relevant test results, not the session's history. Do not tell reviewers which findings to suppress or how to grade them. Reuse applicable checks rather than asking reviewers to rerun the suite.

Each fix assignment names the defect and tests that exercise the changed behaviour. The implementer reports the result before re-review.

## Finish

After all tasks are complete, pass the run base, feature bookmark, progress file and test results to `finishing-development` at Step 2 for final review and delivery.

## Context boundaries

Every implementer, fixer, and task-reviewer dispatch must say that the supplied brief, context and named artefacts are its complete task boundary. Missing requirements go to the controller. This restriction does not apply to the final whole-branch reviewer.

Never:

- Let a task-scoped subagent locate or read the parent plan, neighbouring tasks, progress ledger, prior-task materials or session history.
- Dispatch parallel implementers into the shared working copy.
- Let an implementer commission its own reviewer or perform VCS operations.
- Skip a required review or accept unresolved correctness defects without an explicit user exception.
- Ask the user to settle a routine matter already answered by the approved requirements.

## Integration

- `writing-plans` supplies the approved implementation plan.
- `test-driven-development` governs implementation.
- `verification-before-completion` governs checks.
- `requesting-code-review` supplies the final reviewer template.
- `finishing-development` handles final review, fixes and delivery.
- `executing-plans` is the inline alternative without task subagents.
