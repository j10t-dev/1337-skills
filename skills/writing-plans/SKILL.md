---
name: writing-plans
description: Use for a requested work breakdown or an executable plan after design approval
---

# Writing plans

## Choose the deliverable

For an outline only, give behaviour, order and dependencies. Check those against the request and stop before execution. Self-check against the agreed scope without bookmarks or task metadata. If [review selection](../shared/review.md) calls for independent review, use `requesting-document-review` with the outline and agreed scope. Report the outcome and stop.

For an executable plan follow the steps below. Read [plan format](references/plan-format.md) before authoring or checking it.

Write implementation plans for an engineer with no session history. Specify the simplest implementation that satisfies the approved design using whichever form is clearest and most compact: code, precise instructions, or references to inspected existing code. Settle implementation choices during planning. Supply exact files, interfaces, concrete tests, and verification for each reviewable task. DRY, YAGNI, TDD.

Read `../shared/docs-root.md` for document locations and naming before writing the plan.

**Before writing:**
- Read the design file to understand architecture and design decisions.
- Inspect affected code and relevant helpers, and identify suitable existing implementations to reuse before specifying new code.
- Include an architecture summary in the plan header.

## Scope check

If the design covers multiple independent subsystems, it should have been broken into sub-project designs during brainstorming. If it wasn't, suggest breaking this into separate plans, one per subsystem. Each plan should produce working, testable software on its own.

## Design conformance

Follow the approved design. Ask the user before changing its behaviour, structure, interfaces, or dependencies.

## File structure

Before defining tasks, map every approved programme-design file to its created, modified, or removed plan path and responsibility. Preserve the approved boundaries and supply the concrete implementation within them.

- Give each file one clear responsibility and well-defined interface; prefer focused files over large ones that do too much.
- Keep files that change together in the same area, split by responsibility rather than technical layer.
- Follow existing patterns. File size alone does not justify a split, and additional architectural machinery requires user approval.
- Keep each task self-contained so its changes make sense independently.

## Plan structure: tasks and subtasks

- **PLAN.md:** the complete approved change and its implementation sequence.
- **Task:** one reviewable vertical behaviour increment, normally suitable for one commit. SDD uses one implementer per task and conditional task review; inline execution verifies tasks and hands off to finishing for review. A task traverses every affected layer needed to demonstrate one behaviour, without spanning UI to persistence when the affected system has fewer layers.
- **Subtask:** a logical phase within a task: failing test, minimal implementation, focused verification, refactor, and integrated outcome verification.
- **Step:** one action with a checkable result, stating what changes or is checked and the observable result that proves completion.

## Vertical task boundaries

- **Increment order.** Pick the smallest increment with its own test cycle, observable integrated outcome, and meaningful review gate. Start with a tracer bullet through the primary approved scenario to prove boundaries and the main call path. Follow with core behaviour, smallest viable slices, highest novelty or integration risk, remaining scenario branches, and finally hardening or polish that cannot fit naturally into an earlier slice.
- **Splitting.** Split an oversized task by smaller observable behaviour or scenario branch, not by technical layer. Keep independently observable branches in separate tasks by default; combine branches only when they form one coherent outcome and coupling or size makes separation impractical.
- **Scaffolding and foundations.** Put migrations, shared infrastructure, scaffolding, and preparatory refactors in the first behaviour slice that needs them unless they form an independently safe, testable, and reviewable prerequisite. Any separate foundation task must state why no observable vertical increment is practical, the independently verifiable state it produces, and the later behaviour that consumes it.
- **Integrated verification.** End every task with integrated verification of its observable outcome. Unit checks alone are insufficient when the approved scenario crosses boundaries.
- **Parallelism.** Mark tasks parallel only when they share no files, interfaces, migrations, or state transitions and the executor provides isolated working copies. Shared-copy SDD implementation stays serial; independent read-only legwork may run alongside it. Prefer reduced parallelism over deferred integration, and sequence shared entrypoints and stateful changes.
- **Sizing.** Aim for 1 to 5 tasks per plan and 10 minutes to 2 hours of work per task. Each task must justify fresh subagent context transfer, fit one review gate, and group files that change together. Avoid micro-tasks for setup overhead or splitting tightly coupled files merely to look parallel.

## Write and check

Use [the executable format](references/plan-format.md) for the full header, task fields, exact commit subjects and author checklist. Read the [worked task](references/representative-task.md) before drafting tasks. Name the expected failures and passing controls for each changed behaviour. Check each extracted brief for independence and compare the complete plan with the approved design.

Use [review selection](../shared/review.md). Self-check first. If independent review is required, run `requesting-document-review` with `type=plan` and the approved design path. Proceed on approved or converged within user authority. Stop dependent work on unresolved or unavailable and report the gap. Never hand off a materially revised plan on an old verdict.

## Execution handoff

Leave docs VCS to the user. Preserve an existing execution choice. Otherwise recommend inline execution for tightly coupled work or delegated execution for tasks that benefit from fresh context. Offer only available options and ask for the choice when execution is requested. A plan alone grants no implementation authority.

- Inline execution uses `executing-plans` with verified task outcomes.
- Delegated execution uses `subagent-driven-development` with fresh implementers, controller inspection and any required intermediate verdicts.

Both hand the complete scope to `finishing-development` for verification and applicable review.
