# Formal execution

The controller alone performs authorised jj operations. Keep the selected method through resume. Never change existing work to make a plan fit.

## Start

Read the plan, its required context and the approved design at its absolute path. Check one local `Builds On` target, a distinct `Feature Bookmark` and one exact `Commit` subject per task. Resolve missing authority or conflicting requirements before affected work.

Read `.agents/sdd/progress.md` first. Resume the same run under [recovery](../subagent-driven-development/recovery.md). Replace a previous plan's ledger only when its last final-review state is `Final review -> complete`, optionally followed by a parenthesised outcome. Resume outstanding delivery before replacing that record. Ask on ambiguity. Before first write create `.agents/sdd/.gitignore` containing `*` only if absent. Report tracked progress or trail files. Never untrack them automatically.

For a fresh start require the output bookmark absent, no conflicts and an empty undescribed working copy. Record the resolved base's full change and commit IDs. Position the empty child above that commit if authorised. Use `jj bookmark create <feature> -r <base-commit>`. Verify that the bookmark names the base and is the sole parent of `@`.

```text
plan: /absolute/path/to/plan.md
builds on: feature-a
feature bookmark: feature-b
run base: change <full change ID>, commit <full commit ID>
method: inline or delegated
review: <applicable requirements and requested exceptions>
Task 1 -> change <full change ID>, commit <full commit ID> (complete)
Task 2 -> in progress (fix round 2 of 5)
Task 3 -> pending
Final review -> pending
```

Start tasks pending. Record progress here and decisions under [the trail](../show-me-your-work/SKILL.md) with run ID and absolute plan scope. Establish or reuse the [baseline](verification.md) before edits. Log baseline, acceptance, fixes, waits, rulings, blockers and stops as applicable. When modifying the governing workflow itself, supply the original instructions and prompts from the run base at every handoff and resume, including after compaction.

- **Wait rows:** expected time is the elapsed time of the previous dispatch of the same role in this run, or 15 minutes for the first. Log a `wait` row when a dispatch passes it and again at each doubling, with decision `"<role> dispatch running"`, why `"expected <m> min (previous dispatch | first dispatch)"`, evidence `"<pid or id>, elapsed <m>"`, and result `"open"`.

## Accept one task

Mark the next task in progress. Before acceptance confirm the expected non-empty, undescribed, conflict-free `@` has the feature bookmark as sole parent. Inspect its diff against the brief, verify integrated checks and require [applicable verdicts](review.md). Record the evidence, including `Task N check: <command> -> <last non-blank output line>` and any `Task N note: <substitution>`.

1. Append a `task` row with the planned subject as decision, checks and verdicts supporting acceptance as why, full working-copy change ID as evidence and `open` as result.
2. Run `jj commit -m "<exact planned subject>"`, then `jj bookmark set "<feature>" -r @-`. On interruption or error use recovery before any further transition.
3. Read `jj log -r @- --no-graph -T 'change_id ++ " " ++ commit_id'`. Verify the change ID, aligned bookmark and empty child. Record both full IDs as complete and log acceptance with results and commit ID.

## Finish

Pass the run base, bookmark, progress and evidence to [finishing](../finishing-development/SKILL.md). Record `Final review -> in progress` before dispatch. Preserve the active `(fix round N of 5)` and record each round before starting it. Keep pending verdicts, fixes or user decisions open. Retain the next step and any live dispatch ID with the current checkpoint so recovery can reconcile the worker before retrying.

Only after checks, coverage, verdicts and authorised fixes are settled, refresh rewritten commit IDs from stable change IDs. Record the outcome in the trail and write `Final review -> complete`. For inspection, waiver or accepted self-review append the actual route as `(mechanical inspection)`, `(explicit waiver)` or `(self-review: no subagent tool)`. No automatic integration or publication.
