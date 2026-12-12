---
name: executing-plans
description: "Use when executing an implementation plan inline, without task subagents: the user chose inline execution or no subagent tool is available"
---

# Executing plans

Execute inline when requested or when subagents are unavailable.

Execute the approved plan and supplied context; do not reopen design or plan approval. Ask the controller about missing requirements, or the user when working standalone. Execute all authorised tasks without routine continuation prompts.

## Planned implementation

Implement the plan's decisions, whether supplied as code, precise instructions, or references to existing code, following TDD. Preserve approved behaviour, responsibilities, interfaces, exclusions, and exact cases. Missing production bodies alone do not block execution; unresolved implementation or integration decisions need clarification before dependent work. Additional behaviour or architectural machinery requires user approval.

Extract small local helpers to remove demonstrated duplication. If you find suitable existing code the planner missed, inspect its contract, prefer reuse, and report the substitution. These adjustments must preserve the planned behaviour, architectural boundaries, and dependency constraints. Escalate consequential changes or unresolved conflicts to the controller, or the user when standalone; continue independent specified work.

Preserve exact cases and independently derived expectations. Parameterise one behaviour's inputs and keep distinct operations separate. Use TDD's prose/configuration exception where no useful executable test exists, retaining required checks.

## Start or resume

Use [formal execution](../shared/execution.md) for start, progress, acceptance and finish. On interruption follow [recovery](../subagent-driven-development/recovery.md) first.

## Task loop

For each task in order:

1. Confirm the progress file and feature bookmark identify the accepted tip, then mark the task `in progress`.
2. Keep `@` undescribed with the feature bookmark at `@-`.
3. Follow the plan's skills and TDD steps. Use `verification-before-completion` for required checks; send long output to a file under `.agents/sdd/` and read its tail.
4. Accept the task, and any agreed blocking repair, only when:
   - each changed behaviour has observed failure evidence under TDD, passing controls are retained and all required cases now pass, or the applicable inspection or recovery evidence is recorded;
   - each `Verification` expected result matches actual output;
   - each required project check named by `../shared/verification.md` passes; a failure blocks acceptance until fixed within scope or escalated;
   - each reported substitution or extraction is recorded as `Task N note: <what>`.
5. Obtain any [required intermediate review](../shared/review.md) before accepting under the shared procedure. Use [review handling](../subagent-driven-development/review-handling.md) for findings. Continue in the verified empty child. Leave final review to finishing.

## Failures and blockers

Investigate verification failures against the baseline, changed code and environment, following `../shared/verification.md`. Report commands, actual output and attribution evidence; never dismiss failures as pre-existing or treat a passing rerun as a diagnosis. Failing project tests must be fixed regardless of cause unless blocked by an external dependency, missing environment or destructive scope (stop and report those); escalate unrelated refactoring or feature expansion to the controller, or the user when standalone. Continue only independent authorised work while blocked.

Preserve the task's edits when fixing an agreed blocker, verify both scopes, and update the unaccepted plan entry if the repair changes its instructions or commit subject.

## Completion

Report completed tasks, check results and unresolved blockers to the caller; when standalone, pass these and the progress file to `finishing-development` from Step 1.

## Stop and ask

Escalate missing requirements, scope changes or permissions while continuing independent authorised work.

Stop on unexplained edits, malformed state, identity mismatch, divergence or undocumented recovery. Do not improvise history changes, integration or bookmark movement.

## Integration

**Required workflow skills:**
- `test-driven-development` for task implementation
- `verification-before-completion` before reporting success
- `finishing-development` after standalone execution
