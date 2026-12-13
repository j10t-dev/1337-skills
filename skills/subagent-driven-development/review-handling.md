# Review handling

Use the controller's inspection and any independent findings to decide the next action. The `ruling` rows in `.agents/sdd/decisions.tsv` are the only decision record.

## Rulings and escalations

- **Design-settled findings.** Rule on any finding the approved design settles: fix it when the design requires the behaviour, set it aside when the design excludes it, and log a `ruling` row. A ruling never adds behaviour. Put any finding the design leaves open to the user.
- **Wrong findings or missing context.** Explain mistaken findings directly; ask the user when a consequential disagreement cannot be resolved. If the reviewer lacks context, supply it and let the reviewer finish the assessment.
- **`NEEDS_CONTEXT` and `BLOCKED`.** For `NEEDS_CONTEXT`, supply the missing requirements or code without enlarging the task. For `BLOCKED`, resolve the blocker under the approved design or ask the user; retry only when something relevant has changed.
- **Failures and repairs.** Investigate failures against the baseline under `../shared/verification.md`. Assign repairs for failing project tests regardless of cause (stopping and reporting only on external dependencies, missing environments or destructive scope); require user agreement before unrelated refactoring or feature expansion. Verify a blocking repair together with its task, including it in any required review, and update the unaccepted task's plan instructions if necessary.

## Fix rounds

A round is one fix dispatch (or one inline fix pass) plus verification and any required re-review. Write `fix round N of 5` on the active task or final review line in [progress](../shared/execution.md) before starting each round.

- **Rounds 1 to 3:** reuse the original implementer, or a fresh one on the same model if unavailable.
- **Rounds 4 and 5:** dispatch one fresh implementer on a more capable model under [using-skills](../using-skills/SKILL.md) (or the same model when none is stronger), passing `"A prior implementer attempted this task N times; you own it now"` with the open findings and history in the prompt's `Fix history:` slot.
- **Without an implementer:** the executor fixes its own work under the same five-round cap.
- **After each fix:** run the tests that exercise the change, then check for new defects and mark each finding resolved or open with `file:line` evidence. The required reviewer does this when independent review applies. Otherwise the controller verifies the fix against the brief.
- **At the cap (after round 5):** a ruling may dismiss only a finding the design settles as not a defect; put everything still open to the user with the fix history. Never dispatch a sixth round.

Continue until the review is clean or the cap is reached; escalate genuine blockers rather than declaring them resolved. Final-review fixes in `finishing-development` follow the same rounds and cap on the `Final review` line. On resume continue the recorded round. Inline execution handles any requested task review and passes final review to finishing.
