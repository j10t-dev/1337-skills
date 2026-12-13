# Trail examples and closing procedures

An example, plain-spoken so a reviewer reads it at a glance.

```
ts	run	scope	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	run-a	/home/me/docs/widget/plans/widget.md	baseline	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	run-a	/home/me/docs/widget/plans/widget.md	baseline	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	run-a	/home/me/docs/widget/plans/widget.md	task	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	run-a	/home/me/docs/widget/plans/widget.md	fix	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Supersession

- A correcting row keeps the earlier row's `scope`, `phase`, and `decision` text, and starts its `why` with `supersedes row <line>`, where `<line>` is the 1-based line number of the replaced row (header is line 1; line numbers stay stable because rows are never deleted). The target may itself be a superseding row.
- Supersession is explicit only. Linked rows form a chain whose operative row is its latest row in the file; every earlier member is dropped. Rows that merely repeat text are independent events.
- Identify rows by line number everywhere, including reviewer flags, not by timestamp (`log.sh` records only to the second).
- `stop` rows are never superseded; an audit that finds a wrong stop row reports it directly or in the requested `Attention` block.

## Delivery

- **`result`:**
  - `reviewed: <n> flags` after a successful review;
  - `unreviewed: independent trail review not required` after an audit alone, or `unreviewed: no transcript` when that audit was unavailable;
  - `unreviewed: <reason>` when review was skipped or failed (`no transcript`, `review failed twice`, `no cross-family reviewer`, `reviewer provider unknown`);
  - `awaiting: <reason>` for non-delivery stops, where `<reason>` is `blocker`, `fix cap`, `design question`, or `pause`.

- **Order at stop.** Non-delivery stops run no audit and no review. At delivery, run in order: audit, any required cross-model review, then log the `stop` row.

## Audit the log against the transcript

At delivery, find this run's transcript through [session lookup](../../shared/transcripts.md). Resolve the native session id without any suffix added to distinguish runs. Read only its first line, its last 200 lines or 64 KB (whichever is smaller), and search hits for each in-scope row's decision text. Walk this run's rows (those whose `run` cell is this run's id) against what actually happened:

- Every row maps to a real decision or action.
- Every row's evidence resolves and shows what the row claims.
- Any fork, pivot, or abandoned approach that shaped the work is logged; add missing events as ordinary rows under their original scope.

Correct the log, not the story. Never edit or remove a row, even an invented one: supersede any row whose decision, claim, or evidence is wrong with what actually happened and a resolving pointer. If this run's own work shows an event is wrong, supersede it like any wrong call.

When this skill is active, the controller owns closure. After the work's checks and required verdicts, complete this audit, any required trail review and the delivery `stop` row before sending the final report. Do this once, whether or not a separate finishing workflow runs.

## Cross-model review of the trail

Request a separate trail review only on explicit request or for a concrete unresolved concern about the trail. Otherwise record the audit-only outcome above, disclose missing evidence directly and omit the byline and Attention block. If no transcript was found, do not claim an audit.

### When independent review is required

Dispatch a fresh subagent from a different model family under [using-skills](../../using-skills/SKILL.md) to review the trail. A different family means a different model provider from the model that did the work; self-review is not a substitute. The subagent reads the trail and transcript and flags what the user should notice, without redoing the work.

Pass [trail-reviewer-prompt.md](trail-reviewer-prompt.md), the log, its path, the transcript path, and the run id; the reviewer checks only rows matching that run id.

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

This skill owns the audit format and closes its own log. Other workflows can keep their own progress records without reading or writing this file.
