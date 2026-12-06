---
name: writing-plans
description: Use when design is complete and you need detailed implementation tasks
---

# Writing plans

## Overview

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
- **Task:** one reviewable vertical behaviour increment, normally suitable for one commit. SDD uses one implementer and task review per task; inline execution verifies tasks and hands off to finishing for review. A task traverses every affected layer needed to demonstrate one behaviour, without spanning UI to persistence when the affected system has fewer layers.
- **Subtask:** a logical phase within a task: failing test, minimal implementation, focused verification, refactor, and integrated outcome verification.
- **Step:** one action with a checkable result, stating what changes or is checked and the observable result that proves completion.

Write every task, including a decomposition-only or outline response, with these exact bold fields in order:

```markdown
**Behaviour:** What becomes possible after this task
**Scenario:** The approved scenario or branch this task implements
**Observable outcome:** The integrated check that demonstrates the behaviour
**Dependencies:** Earlier tasks required before this task
**Files:** Every cross-layer file created, modified, or removed
**Interfaces:** Exact contracts consumed and produced
**Implementation:** Chosen implementation and integration edits, using code, precise instructions or named existing code, plus concrete tests, in execution order
**Exclusions:** Explicit non-goals
**Concrete cases:** Inputs, preconditions and independently derived expected outcomes
**Verification:** Exact commands, expected results and integrated outcome check
```

## Vertical task boundaries

- **Increment order.** Pick the smallest increment with its own test cycle, observable integrated outcome, and meaningful review gate. Start with a tracer bullet through the primary approved scenario to prove boundaries and the main call path. Follow with core behaviour, smallest viable slices, highest novelty or integration risk, remaining scenario branches, and finally hardening or polish that cannot fit naturally into an earlier slice.
- **Splitting.** Split an oversized task by smaller observable behaviour or scenario branch, not by technical layer. Keep independently observable branches in separate tasks by default; combine branches only when they form one coherent outcome and coupling or size makes separation impractical.
- **Scaffolding and foundations.** Put migrations, shared infrastructure, scaffolding, and preparatory refactors in the first behaviour slice that needs them unless they form an independently safe, testable, and reviewable prerequisite. Any separate foundation task must state why no observable vertical increment is practical, the independently verifiable state it produces, and the later behaviour that consumes it.
- **Integrated verification.** End every task with integrated verification of its observable outcome. Unit checks alone are insufficient when the approved scenario crosses boundaries.
- **Parallelism.** Mark tasks parallel only when they share no files, interfaces, migrations, or state transitions and the executor provides isolated working copies. Shared-copy SDD implementation stays serial; independent read-only legwork may run alongside it. Prefer reduced parallelism over deferred integration, and sequence shared entrypoints and stateful changes.
- **Sizing.** Aim for 1 to 5 tasks per plan and 10 minutes to 2 hours of work per task. Each task must justify fresh subagent context transfer, fit one review gate, and group files that change together. Avoid micro-tasks for setup overhead or splitting tightly coupled files merely to look parallel.

## Plan document header

Keep global constraints, shared contracts, and required repository context before the first task heading so the SDD `task-brief` helper includes them in every handoff. List shared principles under `Skills to Use` and task-specific principles in their owning tasks, with absolute skill paths and the decisions they bear on.

Start every plan with this header:

```markdown
# [Feature Name] Implementation Plan

> **Controller handoff:** Use `subagent-driven-development` or `executing-plans` to execute this plan. Task-scoped agents follow only their assigned brief and must not start a plan executor.

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach, summarised from the design]

**Design:** [absolute path to the approved design this plan implements]

**Builds On:** `feature-a`
**Feature Bookmark:** `feature-b`

**Tech Stack:** [Key technologies/libraries]

**Skills to Use:**
- test-driven-development
- verification-before-completion
- [Other relevant skills]

**Required Files:** (executor will auto-read these)
- @path/to/file1.py
- @path/to/file2.ts
- [Files the executor needs context from]

## Global Constraints

[The spec's project-wide requirements (version floors, dependency limits, naming and copy rules, platform requirements): one line each, with exact values copied verbatim from the spec. Every task's requirements implicitly include this section.]

## Shared contracts

[Exact interfaces and cross-task decisions every task needs, or "None".]

## Review focus

[At most five input classes or failure modes implied by the approved behaviour that the initial task tests missed, most likely first. Name each expected outcome, using what a reasonable user would expect where the design is silent, and the owning task, then add its test there. Write "None" when no gaps are found. New features require scope agreement.]

---
```

### Required header metadata

- **`Builds On` and `Feature Bookmark`.** `Builds On` must resolve to exactly one existing local bookmark target. `Feature Bookmark` is the new local output bookmark and must be absent at fresh-run start. The first feature may build on `main`; every dependent feature names the preceding feature bookmark. Never guess either value from an older plan, current working copy, plan slug, or stale ledger.
- **`Design`.** Expand `$DOCS_ROOT/$projectName/designs/<slug>.md` to an absolute path. A literal `$DOCS_ROOT`, `$projectName`, or `~` reaches the executor as text it cannot resolve. The controller and document reviewer read the design; task-scoped implementers use only their brief, supplied context, and explicitly named artefacts, asking the controller for missing requirements rather than locating the design, parent plan, or neighbouring tasks.

## Task implementation

Retain `## Task N:` headings and all plan metadata. Every task requires exactly one `**Commit:**` conventional-commit subject describing delivered behaviour, with no task number, plan slug, run ID, or metadata. This is the exact subject passed to the controller helper.

Make every extracted brief self-sufficient: copy exact values, signatures, cases, and constraints verbatim, and supply producer and consumer contracts without requiring access to neighbouring tasks.

- **Binding.** Behaviour, scenario, observable outcome, dependencies, files, public contracts, security properties, architectural boundaries, exclusions, and explicitly required decisions or snippets constrain implementation. Include exact consumed and produced names, parameters, return and error contracts, and boundary decisions. Escalate consequential redesign for controller resolution and any required user approval.
- **Implementation choices.** Specify the approach, components to reuse, integration edits, and consequential algorithm, dependency, or ordering decisions. Use code when it is clearest and most compact; use exact edit instructions or named existing implementations when copying bodies adds repetition. Keep short, useful snippets, supply concrete test bodies and fixtures with independent expectations, and avoid prose that repeats the code. Missing production bodies are acceptable when the rest of the specification settles the choices.
- **Implementation discretion.** Implementers may extract small local helpers for demonstrated duplication or reuse suitable existing code the planner missed after checking its contract and reporting the substitution. Adjustments must preserve approved behaviour, responsibilities, interfaces, and dependency constraints; escalate consequential changes or unresolved conflicts to the controller.
- **Cases and verification.** Specify actual inputs, preconditions, expected results, and side effects. Use one parameterised case table for inputs exercising the same behaviour and separate tests for distinct behaviours. Derive expectations independently of implementation (see @../test-driven-development/writing-good-tests.md). Require TDD RED before implementation, focused GREEN, and integrated outcome verification with exact commands and expected results; label illustrative commands clearly. Apply TDD's prose/configuration exception where no useful executable test exists, keeping required project checks.

### Representative task

Read [references/representative-task.md](references/representative-task.md) before writing the first task; it shows every field filled for one small change.

## Blocking gaps (no placeholders)

Every task must settle the decisions its implementation needs. Do not leave:

- Necessary behaviour or decisions as "TBD", "TODO", "add validation", or "handle edge cases" without actual rules and outcomes.
- Unresolved implementation or integration choices behind generic instructions to add validation, helpers, or error handling.
- Tests without concrete cases and independently derived expectations.
- An undecided boundary, such as whether `expiresAt == now` is expired; clarify before dependent implementation.
- "Similar to Task N" instead of the requirements the extracted brief needs.
- Consumed types, functions, or contracts neither supplied nor available in explicitly named repository context.

## Plan review (before sharing with user)

Self-review the plan and fix any issues inline before sharing it:

- **Spec coverage.** Every design requirement maps to a task or an explicit non-goal.
- **File accuracy.** Every path exists or is marked `Create:`. For a representation migration, trace each changed union or discriminant through all producers, consumers, nested failures, and partial-success paths, accounting for every affected file in the task's file list or an unchanged-contract exclusion.
- **Programme-design conformance.** Planned files, responsibilities, public interfaces, consequential seams, and scenario paths match the approved `Program Design`; return material conflicts to design revision.
- **Verticality and sizing.** Every normal task is one coherent, commit-sized observable behaviour increment, large enough to justify subagent context transfer and small enough to review independently, rather than a horizontal layer batch or test-only follow-up. Any foundation-only task states its justification, verifiable state, and consumer.
- **Dependencies and parallel safety.** Sequential dependencies are ordered; parallel tasks share no files, interfaces, migrations, or state transitions.
- **TDD, cases, and verification.** Every task has concrete cases with independent expectations (parameterised for one behaviour, separate tests for distinct behaviours), RED before implementation, focused GREEN, integrated outcome verification, and exact commands with expected results (illustrative commands labelled), or TDD's prose/configuration exception where applicable.
- **Implementation completeness and reuse.** Code, precise instructions, and named references settle choices and consider existing reuse candidates.
- **Proportion.** Replace production bodies already determined by interfaces and tests with signatures and one-line approaches, keeping test bodies, cases, and copied contracts. A plan several times the design's length, or dominated by production code blocks, is the signal to prune.
- **Review focus.** Add missing input classes and failure modes implied by approved behaviour to their owning tasks and summarise them in `Review focus`, without introducing new features.
- **Scope and complexity.** Every new mechanism serves the approved design; equivalent outputs alone do not justify extra machinery.
- **Type consistency.** Types, method signatures, and property names match across tasks (for example, `clearLayers()` in Task 3 vs `clearFullLayers()` in Task 7 is a bug).
- **Context sufficiency.** A task-scoped executor can complete each task from its extracted brief, supplied context, and named artefacts alone.
- **Required metadata.** `Builds On` resolves to exactly one existing local bookmark target, `Feature Bookmark` is a distinct semantic output bookmark absent at fresh-run start (with dependent plans forming one explicit stack), and every task has exactly one conventional-commit subject describing delivered behaviour with no task number or plan/run metadata. A plan missing any of these three field classes is incomplete and must not execute until the user supplies it.

## Independent review

- Load `requesting-document-review` and run it on the written plan (`type=plan`, `design-ref` = the approved design path).
- This handoff always runs; there is no trivial-skip path.
- Once that loop terminates, proceed to Execution handoff with the resulting plan.

## Execution handoff

**VCS for the docs repo is the user's responsibility. Do not run jj/git commands in `$DOCS_ROOT` unless the user explicitly asks.**

Preserve the user's existing execution choice. Otherwise recommend an approach based on task coupling, risk, the benefit of independent task reviews and plan length (later tasks of a long plan would run inline on a compacted context), then present these options:

**"Plan complete and saved to `<plan-file>`. Two execution options:**

**1. Subagent-Driven** - Fresh implementer per task and independent task review; useful when those reviews justify the context transfer

**2. Inline Execution** - Execute and verify in this session with less coordination overhead, then hand off to finishing-development for independent final review

**Recommended: <option>, because <one plan-derived reason>**

**Which approach?"**

Offer only inline execution when subagents are unavailable.

**If Subagent-Driven chosen:**
- Load the `subagent-driven-development` skill via the current harness's skill-loading mechanism
- Stay in this session
- Fresh subagent per task + code review

**If Inline Execution chosen:**
- Load the `executing-plans` skill via the current harness's skill-loading mechanism
- Execute and verify, then hand off to finishing-development for final review and delivery; pause execution for consequential decisions or missing authority
