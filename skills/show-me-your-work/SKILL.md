---
name: show-me-your-work
description: "Keep a reviewable TSV decision trail for long-running, unattended, or multi-phase work and for every formal plan run. Use for /show-me-your-work, autonomous or multi-phase runs, or work a human reviews after stepping away."
---

# Show me your work

Keep one canonical log.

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

An example, plain-spoken so a reviewer reads it at a glance.

```
ts	run	scope	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	run-a	/home/me/docs/widget/plans/widget.md	baseline	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	run-a	/home/me/docs/widget/plans/widget.md	baseline	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	run-a	/home/me/docs/widget/plans/widget.md	task	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	run-a	/home/me/docs/widget/plans/widget.md	fix	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Logging a row

Write each entry the way you'd tell a teammate what you did. Plain words, concrete actions, no AI speak or abstract jargon.

Use the helper `bash <skill dir>/scripts/log.sh <absolute logfile> <run> <scope> <phase> <decision> <why> <evidence> <result>` from any directory; paths are absolute. It requires `bash` and `flock`, and serialises initialisation and appends through a lock on the log file. It stamps `ts`, writes the header on first use, strips stray tabs/newlines, and prefixes any cell starting with `=`, `+`, `-`, or `@` with a single quote. A bare `printf` appending a row works too, but mind those same bytes if cells come from generated or user-supplied text.

Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. For loop runs, one row per iteration. Skip the trivial and self-evident.

Every checkpoint row carries a why or evidence that the plan ledger lacks: verdict summaries, commit IDs, elapsed times, reasons.

A run is one session transcript, including its later turns, a compaction of it and a harness-level resume of the same session; a new session or a replacement agent is a new run. Plan scope is every row whose scope is the plan path; run scope is every row whose run is the id. Two sessions may write at once; attribution never reads a neighbouring row.

### Rulings

A ruling row has phase `ruling`, decision `<what>`, why `<design clause>`, evidence `<design path>#<section>`, and result `applied` or `set aside`. These rows are the only ruling record. Ad-hoc work with no trail states rulings in the report instead.

## Where it lives

By default the log is `<repo>/.agents/sdd/decisions.tsv`, ignored by `<repo>/.agents/sdd/.gitignore`; before the first row create that file containing `*` if absent, never overwriting. If the log is already tracked, tell the user, since untracking needs instruction. Ask the user to commit it when a reviewer needs the trail to trust the result; that needs the ignore rule lifted, which is the user's VCS change.

## Rules

- **Append-only.** Never edit or delete history; a wrong call gets a new row that supersedes it.
- **Scripted evidence.** Prefer evidence produced by committed scripts over hand-made one-offs.

### Supersession

- A correcting row keeps the earlier row's `scope`, `phase`, and `decision` text, and starts its `why` with `supersedes row <line>`, where `<line>` is the 1-based line number of the replaced row (header is line 1; line numbers stay stable because rows are never deleted). The target may itself be a superseding row.
- Supersession is explicit only. Linked rows form a chain whose operative row is its latest row in the file; every earlier member is dropped. Rows that merely repeat text are independent events.
- Identify rows by line number everywhere, including reviewer flags, not by timestamp (`log.sh` records only to the second).
- `stop` rows are never superseded; an audit that finds a wrong stop row reports it in the `Attention` block.

## Stopping and resuming

A stop is any end of a turn that awaits the user: delivery, a blocker or fix-cap question, an open design question, or a deliberate pause. End every stop with a `stop` row:

- **`decision`:** verified-state claim. Under a formal run, the next action stays in `progress.md`; under an ad-hoc run, the `stop` row also names the next action since no `progress.md` exists.
- **`why`:** `delivery`, `blocker`, `fix cap`, `design question`, or `pause`.
- **`evidence`:** key artefact paths.
- **`result`:**
  - `reviewed: <n> flags` after a successful review;
  - `unreviewed: independent trail review not required` after an audit alone, or `unreviewed: no transcript` when that audit was unavailable;
  - `unreviewed: <reason>` when review was skipped or failed (`no transcript`, `review failed twice`, `no cross-family reviewer`, `reviewer provider unknown`);
  - `awaiting: <reason>` for non-delivery stops, where `<reason>` is `blocker`, `fix cap`, `design question`, or `pause`.

- **Order at stop.** Non-delivery stops run no audit and no review. At delivery, run in order: audit, any required cross-model review, then log the `stop` row.
- **Resuming.** Under a formal run, follow `recovery.md`. Without `progress.md`, resume the request the user names, or the scope of the newest ad-hoc `stop` row. Redo nothing already recorded as done in that scope, and verify any inherited "verified" claim against the real artefact before building on it.

## Audit the log against the transcript

At the end of the run, before handing back, check the log told the truth. Find this run's transcript through [../shared/transcripts.md](../shared/transcripts.md); read only its first line, its last 200 lines or 64 KB (whichever is smaller), and search hits for each in-scope row's decision text. Walk this run's rows (those whose `run` cell is this run's id) against what actually happened:

- Every row maps to a real decision or action.
- Every row's evidence resolves and shows what the row claims.
- Any fork, pivot, or abandoned approach that shaped the work is logged; add missing events as ordinary rows under their original scope.

Correct the log, not the story. Never edit or remove a row, even an invented one: supersede any row whose decision, claim, or evidence is wrong with what actually happened and a resolving pointer. If this run's own work shows an event is wrong, supersede it like any wrong call.

Whenever `finishing-development` runs for the work, its Step 3 owns this audit and the review below, audit first; run them yourself only when the run ends without it.

## Cross-model review of the trail

Request a separate trail review only on explicit request or for a concrete unresolved concern about the trail. Otherwise record the audit-only outcome above, disclose missing evidence directly and omit the byline and Attention block. If no transcript was found, do not claim an audit.

When triggered, dispatch a fresh subagent from a different model family under [using-skills](../using-skills/SKILL.md) to review the trail. A different family means a different model provider from the model that did the work; self-review is not a substitute. The subagent reads the trail and transcript and flags what the user should notice, without redoing the work.

Pass [references/trail-reviewer-prompt.md](references/trail-reviewer-prompt.md), the log, its path, the transcript path, and the run id; the reviewer checks only rows matching that run id.

- **Provider check.** Start the `Attention` section with `reviewed by <provider>/<model>` from the dispatched reviewer. Compare the reviewer's provider with the running model's provider:

  | Provider match | `reviewed by` suffix | `stop` row `result` |
  |---|---|---|
  | Different provider | none | `reviewed: <n> flags` |
  | Same provider | `(same family)` | `unreviewed: no cross-family reviewer` |
  | Either side unknown | `(provider unknown)` | `unreviewed: reviewer provider unknown` |

- **Success and fallback.** A review succeeds when the delegate completes and its response starts with `Attention`; the controller prepends the `reviewed by <provider>/<model>` line from dispatch metadata. Otherwise retry once, then record the failure in the block (`unreviewed: review failed twice`). If no suitable reviewer exists, write `reviewed by none` with the reason. If no transcript was found, skip both audit and review and write `reviewed by none` with `no transcript found`.
- **Hand-back format.** End the delivery report (under `finishing-development`) or final reply (without it) with `Attention`, leading with the `reviewed by ...` line followed by bullets pointing at `row <line>` or a transcript moment (`No flags` is valid). Intermediate replies carry no `Attention` section.

## Reviewing the trail

Read top to bottom, follow the evidence pointers, spot-check. GitHub renders a committed TSV as a table. `column -s$'\t' -t decisions.tsv` renders it in a terminal.

## Composing this skill

Other skills route their audit trail here instead of inventing one. Reference it by name and let it own the format. Don't restate the columns.
