# Formal execution

The controller alone performs authorised jj operations. Keep the selected method through resume. Never change existing work to make a plan fit.

## Start

Read the plan, its required context and the approved design at its absolute path. Check one local `Builds On` target, a distinct `Feature Bookmark` and one exact `Commit` subject per task. Resolve missing authority or conflicting requirements before affected work.

Read `.agents/sdd/progress.md` first. Resume the same run under [recovery](../subagent-driven-development/recovery.md). Replace a previous plan's ledger only when its last final-review state is `Final review -> complete`, optionally followed by a parenthesised outcome. Resume outstanding delivery before replacing that record. Ask on ambiguity. Before first write create `.agents/sdd/.gitignore` containing `*` only if absent. Report a tracked progress file. Never untrack it automatically.

For a fresh start require the output bookmark absent, no conflicts and an empty undescribed working copy. Record the resolved base's full change and commit IDs. Position the empty child above that commit if authorised. Use `jj bookmark create <feature> -r <base-commit>`. Verify that the bookmark names the base and is the sole parent of `@`.

```text
plan: /absolute/path/to/plan.md
builds on: feature-a
feature bookmark: feature-b
run base: change <full change ID>, commit <full commit ID>
method: inline or delegated
review: <applicable requirements and requested exceptions>
Task 1 -> change <full change ID>, commit <full commit ID> (complete)
Task 1 subject: <exact planned subject>
Task 2 -> in progress (fix round 2 of 5)
Task 3 -> pending
Final review -> pending
```

Start tasks pending. Establish or reuse the [baseline](verification.md) before edits. When modifying the governing workflow itself, supply the original instructions and prompts from the run base at every handoff and resume, including after compaction.

## Progress and decisions

Keep the plan's current state in `progress.md`. Record the baseline, checks and review evidence with the step they support. For each ruling, record the decision, the design clause that settles it and any outstanding action. Identify which earlier decision a correction replaces. Keep the current fix round, blockers, live dispatch IDs and next action up to date before pausing or handing off.

## Accept one task

Mark the next task in progress. Before acceptance confirm the expected non-empty, undescribed, conflict-free `@` has the feature bookmark as sole parent. Inspect its diff against the brief, verify integrated checks and require [applicable verdicts](review.md). Record the evidence, including `Task N check: <command> -> exit <status>, <result>` with the log path when output was saved, and any `Task N note: <substitution>`.

1. Before committing, record `Task N -> accepting change <full working-copy change ID>, subject <exact planned subject>` in `progress.md` alongside the checks and verdicts. Retain the fix count until acceptance completes.
2. Run `jj commit -m "<exact planned subject>"`, then `jj bookmark set "<feature>" -r @-`. On interruption or error use recovery before any further transition.
3. Read `jj log -r @- --no-graph -T 'change_id ++ " " ++ commit_id'`. Verify the change ID, aligned bookmark and empty child. Mark the task complete with both full IDs, retaining its subject and evidence.

## Finish

Read the plan's sections after its last task. Before final review, run the checks they assign to this stage, compare each expected result and record `Closing check: <command> -> exit <status>, <result>`. Self-review records and handoff notes are not steps.

- **A check fails:** treat the repair as a final-review fix. Record `Final review -> in progress (fix round N of 5)` first, keep the edits in `@` and rerun the check. These rounds count towards the final-review cap.
- **A check needs the user:** ask before final review. If the user declines or defers it, ask whether they accept the unverified gap, then record their answer and name the gap in the delivery report.
- **Release steps such as deploying or publishing:** keep them pending until the user authorises them and list them in the delivery report.

Pass the run base, bookmark, progress and evidence to [finishing](../finishing-development/SKILL.md). Record `Final review -> in progress` before dispatch. Preserve the active `(fix round N of 5)` and record each round before starting it. Keep pending verdicts, fixes or user decisions open. Retain the next step and any live dispatch ID with the current checkpoint so recovery can reconcile the worker before retrying.

Only after checks, coverage, verdicts and authorised fixes are settled, refresh rewritten commit IDs from stable change IDs. Record the outcome in `progress.md` and write `Final review -> complete`. For inspection, waiver or accepted self-review append the actual route as `(mechanical inspection)`, `(explicit waiver)` or `(self-review: no subagent tool)`. No automatic integration or publication.
