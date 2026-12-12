# Resume a formal plan

Read `.agents/sdd/progress.md` and the plan it names. Restore the [current decisions](../shared/execution.md#progress-and-decisions) and outstanding actions. Follow explicit corrections. If a decision or acceptance record is missing or ambiguous, stop the affected step and resolve it before continuing.

Verify plan path, method, review requirements, base IDs, recorded subjects, ancestry, bookmark and working copy against [formal execution](../shared/execution.md). Restore original instructions for a self-editing run. Verify inherited claims against actual artefacts and checks. Stop affected operations on unexplained edits, conflicts, ambiguous rewrites or identity mismatches. Ask before any repair outside existing authority.

| Verified state | Next action |
|---|---|
| Pending or unfinished task above the accepted tip | Preserve edits, fixes and the current round. Reconcile live workers first. Resume the recorded implementation, verification or review step. |
| Task marked `accepting`, no commit | Match its full change ID to the working copy and subject to the plan. Recheck evidence and required verdicts before continuing acceptance. |
| Task committed, bookmark behind | Require the exact recorded change ID and subject, checks, verdicts and single parent at the previous tip, with an empty undescribed child above the task. Advance only the authorised feature bookmark to that task. |
| Bookmark aligned, records behind | Verify the same proof and ancestry. Complete the task entry with the verified IDs and evidence. Never repeat a commit. |
| Reviewed, authorised rewrite | Resolve each stable change ID uniquely. Verify the new range and coverage before refreshing commit IDs. |
| All tasks complete under either method | Return to [finishing](../finishing-development/SKILL.md) at the first incomplete step, including any outstanding delivery work. |

Preserve pending decisions and task and final fix counts. Continue an interrupted round before counting another. After a fifth unsuccessful round apply [the cap](review-handling.md#fix-rounds). A missing verdict keeps required review open.
