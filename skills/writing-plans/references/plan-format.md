# Executable plan format

Write every executable task with these exact bold fields in order:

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

## Plan document header

Keep global constraints, plan-wide non-goals, shared contracts, and required repository context before the first task heading so the SDD `task-brief` helper includes them in every handoff. Put only controller work after the last task, such as closing checks or release steps, and never start a heading there with `Task N`. The helper leaves those sections out of every brief. List shared principles under `Skills to Use` and task-specific principles in their owning tasks, with absolute skill paths and the decisions they bear on.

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

## Non-goals

[Plan-wide exclusions copied from the design, or "None".]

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
- **Cases and verification.** Specify actual inputs, preconditions, expected results, and side effects. Use one parameterised case table for inputs exercising the same behaviour and separate tests for distinct behaviours. Derive expectations independently of implementation (see ../../test-driven-development/writing-good-tests.md). Name expected failing assertions for each new or corrected behaviour and the controls expected to pass throughout. Require TDD RED before implementation, focused GREEN, and integrated outcome verification with exact commands and expected results; label illustrative commands clearly. Apply TDD's prose/configuration exception where no useful executable test exists, keeping required project checks.

### Representative task

Read [representative-task.md](representative-task.md) before writing the first task; it shows every field filled for one small change.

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
