---
name: show-me-your-work
description: Keep a decision trail for formal plans, unattended work, handoffs or an explicit request to show your work.
---

# Show me your work

Keep a trail for every formal plan, explicit request for a trail, unattended run or handoff. An interactive explanation alone needs none.

## The format

A single TSV file, one row per decision. Cells stay single-line. Evidence is a pointer, not prose.

Copy `references/decision-log-template.tsv` (the header row) to start a clean log. Columns:

- **ts.** ISO8601 timestamp.
- **run.** The run id: the session id from the transcript lookup in [../shared/transcripts.md](../shared/transcripts.md), held in working context. A controller with no run id in context is a new run and, when the log already holds `<id>`, takes the next unused suffix (`<id>-2`, then `<id>-3`). Use `<yyyy-mm-dd>-<request slug>-<uuid>` when no session matches; generate a fresh random UUID with `uuidgen --random` for each new run.
- **scope.** The absolute plan path under a formal plan, or a one-line request slug for ad-hoc work. A plan switch changes the value the next rows carry and writes nothing.
- **phase.** The row type: `baseline`, `task`, `fix`, `wait`, `blocker`, `ruling`, `review`, `stop`.
- **decision.** What was chosen or done, one line.
- **why.** The reason in plain words. If a principle drove it, say it plainly, not as a jargon tag.
- **evidence.** A link or path that proves it: commit SHA, PR number, `file:line`, or an artefact, trace, or screenshot path. Never a paragraph.
- **result.** The outcome or predicate state: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

See [example rows](references/trail-details.md) for the complete format.

## Logging a row

Write each entry the way you'd tell a teammate what you did. Plain words, concrete actions, no AI speak or abstract jargon.

Use the helper `bash <skill dir>/scripts/log.sh <absolute logfile> <run> <scope> <phase> <decision> <why> <evidence> <result>` from any directory; paths are absolute. It requires `bash` and `flock`, and serialises initialisation and appends through a lock on the log file. It stamps `ts`, writes the header on first use, strips stray tabs/newlines, and prefixes any cell starting with `=`, `+`, `-`, or `@` with a single quote. A bare `printf` appending a row works too, but mind those same bytes if cells come from generated or user-supplied text.

Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. For loop runs, one row per iteration. Skip the trivial and self-evident.

Each checkpoint adds evidence or reasoning beyond the plan's progress record. Log the baseline, verified task outcomes, fix rounds, blockers and review verdicts as they occur. For a pending dispatch, log a `wait` row with its role, ID and elapsed time after the previous dispatch duration for that role in this run, or 15 minutes for the first, then at each doubling.

A run is one session transcript, including its later turns, a compaction of it and a harness-level resume of the same session; a new session or a replacement agent is a new run. Plan scope is every row whose scope is the plan path; run scope is every row whose run is the id. Two sessions may write at once; attribution never reads a neighbouring row.

### Rulings

A ruling row has phase `ruling`, decision `<what>`, why `<design clause>`, evidence `<design path>#<section>`, and result `applied` or `set aside`. Use `open` until the outcome is known. The log explains the history. Formal plans recover from [progress and decisions](../shared/execution.md#progress-and-decisions) independently of this log.

## Where it lives

By default the log is `<repo>/.agents/sdd/decisions.tsv`, ignored by `<repo>/.agents/sdd/.gitignore`; before the first row create that file containing `*` if absent, never overwriting. If the log is already tracked, tell the user, since untracking needs instruction. Ask the user to commit it when a reviewer needs the trail to trust the result; that needs the ignore rule lifted, which is the user's VCS change.

## Rules

- **Append-only.** Never edit or delete history; a wrong call gets a new row that supersedes it.
- **Scripted evidence.** Prefer evidence produced by committed scripts over hand-made one-offs.

Use [supersession](references/trail-details.md#supersession) when correcting or interpreting earlier rows. Stops are immutable.

## Stopping and resuming

A stop is any end of a turn that awaits the user: delivery, a blocker or fix-cap question, an open design question, or a deliberate pause. End every stop with a `stop` row:

- **`decision`:** verified-state claim. Under a formal run, the next action stays in `progress.md`; under an ad-hoc run, the `stop` row also names the next action since no `progress.md` exists.
- **`why`:** `delivery`, `blocker`, `fix cap`, `design question`, or `pause`.
- **`evidence`:** key artefact paths.
- **`result`:** For non-delivery stops use `awaiting: <reason>` without an audit or review. At delivery follow [closing procedures](references/trail-details.md#delivery) for the transcript audit, any requested or specifically triggered independent review, then the stop result.
- **Resuming.** Under a formal run, follow [recovery](../subagent-driven-development/recovery.md). Without `progress.md`, resume the request the user names, or the scope of the newest ad-hoc `stop` row. Redo nothing already recorded as done in that scope, and verify any inherited "verified" claim against the real artefact before building on it.
