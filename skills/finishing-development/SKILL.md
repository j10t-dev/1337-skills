---
name: finishing-development
description: Use when implementation is complete, all tests pass, and you need to decide how to integrate the work
---

# Finishing development work

## Overview

Verify the work, apply the required review, and deliver a concise completion report without performing integration.

For formal plans, follow [formal execution](../shared/execution.md#finish). Check progress on entry and mark final review in progress before dispatch.

**Core principle:** Verify -> Review -> Deliver.

## The process

### Step 1: Verify tests

Use `verification-before-completion` to reuse existing results and fill gaps. If verification and review are complete, enter Step 3, retaining its outstanding-work gate.

```bash
# Run project's test suite
npm test / cargo test / pytest / go test ./...
```

**If tests fail:**
```
Tests failing (<N> failures). Must fix before completing:

[Show failures]

Cannot deliver until tests pass or the user explicitly changes the delivery requirement.
```

Stop affected delivery unless the user explicitly accepts the stated limitation.

**If tests pass:** Continue to Step 2.

### Step 2: Code review

Complete the [verification maintenance gate](../shared/verification-maintenance.md) before dispatching the final reviewer, including when execution enters directly at this step. Pass its result and maintenance edits with the review.

Apply [review selection](../shared/review.md) to the complete verified change including maintenance. Reuse matching evidence. Record inspection for a mechanical change or an explicit waiver where granted. Otherwise use `requesting-code-review` for the selected review. Supply the run base through the feature bookmark (through `@` for pending fixes), or the exact ad hoc diff, with requirements, checks and risk evidence. A missing required verdict blocks delivery.

When independent review is required and no subagent tool exists, read `../requesting-code-review/code-reviewer.md` and perform that review yourself as a separate pass over the same boundary. Label it a self-review in the delivery report and ask whether that is enough; under a formal plan, keep `Final review -> in progress` until the user accepts, then record the self-review route at closure. If the user rejects, dispatch a reviewer when one is available.

**Handling review findings:**

- Triage findings under `receiving-code-review`, within the rounds and five-round cap of `../subagent-driven-development/review-handling.md`; re-read `review-handling.md` before each fix pass.
- Under a formal plan, record `Final review -> in progress (fix round N of 5)` in `.agents/sdd/progress.md`.
- Under a formal plan or when a trail exists, log to `.agents/sdd/decisions.tsv` under `../show-me-your-work/SKILL.md`: a `ruling` row for each finding or Declined-to-judge line the approved design settles, a `fix` row when a fix round opens, and a `review` row with the final outcome.
- For ad-hoc work without a trail, the user's request settles findings; state the reason in the delivery report.
- Explain mistaken findings directly, escalate blockers, and put anything still open at the cap to the user.

After a clean final review of a formal plan, if authorised and fixes remain, absorb them into its task commits with `jj absorb --from @ --into '<run-base>..<Feature Bookmark>'`. List what remains with `jj diff --summary -r @`: squash task files into their task commit, ask if ownership is unclear, and put files that belong to no task (notes, scratch output) to the user. Refresh completed commit IDs in the progress file; leave the run base and other features untouched. Reuse verification and review when the code is unchanged.

For every satisfied formal route, [close final review](../shared/execution.md#finish) once the delivered range and checks match the reviewed work. Record the actual outcome even when inspection, waiver or accepted self-review replaces a verdict.

### Step 3: Deliver completion report

Deliver only when required checks pass and review is complete, or state the limitations the user explicitly accepted.

Confirm the review decision, required verdicts and evidence cover the delivered scope. Return to Step 2 for gaps. Confirm the maintenance gate's result covers the final state. If it is missing or invalidated, complete it and review any resulting edits before delivery; entering directly at Step 3 does not bypass the gate.

When `.agents/sdd/decisions.tsv` holds a row for this run's id, run the closing sequence under `../show-me-your-work/SKILL.md` ("Stopping and resuming") before writing the report:

1. Audit this run's rows against the transcript.
2. Derive the scope's operative ruling rows.
3. Apply the trail skill’s independent review trigger and record the actual outcome.
4. Log the `stop` row.

Keep the report concise and include:

- the outcome and checked scope;
- the scope's operative ruling rows in order (or, without a trail, the rulings stated during review);
- any Declined-to-judge lines left for the user;
- when independent trail review was requested or triggered, the closing `reviewed by` line and `Attention` block.

**Do not perform integration operations** (rebase shared work, move bookmarks, submit externally, create or update PRs, or advance the target bookmark) unless the user explicitly asks. The user controls final jj/git-colocated integration.

## Delivery boundaries

- Verify tests before delivering; never deliver with unresolved failures unless the user explicitly changes the delivery requirement.
- Never delete work, push, submit, move bookmarks, or rewrite shared history without explicit user instruction.
- Ask for the specific decision needed rather than an open-ended "What should I do next?".
