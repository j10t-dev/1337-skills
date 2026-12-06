---
name: subagent-driven-development
description: Use when executing implementation plans with independent tasks in the current session
---

# Subagent-driven development

Follow `working-with-subagents` for all model selection, tool bounds and delegation mechanics.

Dispatch a fresh implementer and task reviewer for each task, then a final whole-branch reviewer after implementation.

The approved design is the source of truth. Follow the plan; ask before adding behaviour or architecture. Execute authorised tasks without routine continuation prompts.

Rule on conflicts, ambiguities and reviewer findings that the approved design settles, and log each as a `ruling` row in `.agents/sdd/decisions.tsv` under `../show-me-your-work/SKILL.md`. A ruling never adds behaviour. Ask the user about anything the design leaves open, about a `BLOCKED` you cannot resolve, and at the fix cap.

## Dispatch

Every implementer, fixer, and task-reviewer dispatch explicitly supplies a model and reasoning effort selected under `working-with-subagents`. Every final-review dispatch does the same. Use known inheritance when no explicit model is exposed. The final whole-branch reviewer handles architecture and high-risk judgement, so use the most capable available model.

Keep implementation serial in a shared working copy. Independent read-only work may run concurrently. Only the controller performs VCS operations.

Every implementer, fixer, and task-reviewer dispatch includes:

- the complete task, common plan requirements, required code and interfaces;
- scope, writable paths, necessary tools and exclusions;
- relevant baseline commands, results and elapsed times;
- the task-scoped context boundary from the prompt template.

Supply this context directly or by reference when a file is useful. `bash <skill dir>/scripts/task-brief PLAN_FILE N` (run from any directory; paths are absolute) extracts common plan requirements and the selected task, ignoring headings inside code blocks. Check handoff completeness before dispatch. Further delegation requires controller permission.

## Start or resume

1. Read the plan, the approved design named by its `Design:` line (stop and ask if it is missing or unreachable), its required context and skills, `Builds On`, `Feature Bookmark`, and each task's `Commit` subject. Ask about missing or conflicting requirements the design does not settle.
2. Resolve `Builds On` to one local bookmark target and retain its full change and commit IDs as the run base.
3. Read `.agents/sdd/progress.md` if it exists; its `plan:` line identifies the plan it records. To resume that plan, follow [recovery.md](recovery.md); do not restart completed tasks. A fresh run overwrites the file only when it shows `Final review -> complete`; otherwise stop and ask.
4. On a fresh run, require the feature bookmark to be absent and stop on unexplained edits. Position empty `@` on the run base with `jj new <Builds On>` if needed, then create the declared feature bookmark there.
5. Establish the baseline under `verification-before-completion` before source edits.

## Progress

Keep the repository's current progress in `.agents/sdd/progress.md`. Before its first write, create `.agents/sdd/.gitignore` containing `*` if it does not exist; never overwrite an existing one. If `progress.md` is already tracked from an earlier run, tell the user; untracking is a VCS operation that needs their instruction. This is the single record of completed work, work underway and where to resume after compaction.

```text
plan: /absolute/path/to/plan.md
builds on: feature-a
feature bookmark: feature-b
run base: change <full change ID>, commit <full commit ID>

Task 1 -> change <full change ID>, commit <full commit ID> (complete)
Task 2 -> in progress (fix round 2 of 5)
Task 3 -> pending
Final review -> pending | in progress | complete
```

Create the file when starting a plan and update it as work progresses. The task line carries `fix round N of 5` while fixes run. Rulings and checkpoints go to the trail, `.agents/sdd/decisions.tsv`, under `../show-me-your-work/SKILL.md`; `progress.md` records state, the trail records why.

- **Events to log:** baseline, task acceptance (verdict summary and commit ID), each fix round opened (phase `fix`), each long reviewer wait, each blocker, and each stop.
- **Wait rows:** expected time is the elapsed time of the previous dispatch of the same role in this run, or 15 minutes for the first. Log a `wait` row when a dispatch passes it and again at each doubling, with decision `"<role> dispatch running"`, why `"expected <m> min (previous dispatch | first dispatch)"`, evidence `"<pid or id>, elapsed <m>"`, and result `"open"`.
- **Row metadata:** every row carries this run's id and the plan path as scope; keep the run id from context across compaction.

## Task loop

1. Mark the next task `in progress` and keep its undescribed `@` directly above the feature bookmark.
2. Dispatch a fresh implementer using [implementer-prompt.md](implementer-prompt.md).
3. For `DONE`, send the task, implementer response and diff to a fresh reviewer using [task-reviewer-prompt.md](task-reviewer-prompt.md). For `DONE_WITH_CONCERNS`, include the concerns. For `NEEDS_CONTEXT` or `BLOCKED`, supply the missing context or resolve the blocker before continuing. A `NEEDS_CONTEXT`, `BLOCKED` or `DONE_WITH_CONCERNS` status is handled under step 4's re-read rule.
4. Require passing checks and both spec-compliance and code-quality verdicts. Read [review-handling.md](review-handling.md) each time review feedback or a non-`DONE` status arrives, even when you read it earlier: it holds the fix cap, and your memory of it does not survive compaction. Handle the feedback under it; fix genuine defects and re-review.
5. Accept the task using the sequence below, mark it complete and continue.

The controller uses the reviewers' verdicts and reported check results; it does not conduct an additional code review.

### Accepting a task

1. Confirm the non-empty, undescribed `@` has the feature bookmark as its sole parent.
2. Run `jj commit -m "<exact planned subject>"`.
3. Run `jj bookmark set "<Feature Bookmark>" -r @-`.
4. Read `@-` with `jj log -r @- --no-graph -T 'change_id ++ " " ++ commit_id'` and update the task's completed IDs.

This authorises only the declared feature bookmark and planned task commits. Reviewed final fixes are absorbed during finishing; other history changes, integration and external actions still require user permission.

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
- Skip task review or accept unresolved correctness defects without an explicit user exception.
- Ask the user to settle a routine matter already answered by the approved requirements.

## Integration

- `writing-plans` supplies the approved implementation plan.
- `test-driven-development` governs implementation.
- `verification-before-completion` governs checks.
- `requesting-code-review` supplies the final reviewer template.
- `finishing-development` handles final review, fixes and delivery.
- `executing-plans` is the inline alternative without task subagents.
