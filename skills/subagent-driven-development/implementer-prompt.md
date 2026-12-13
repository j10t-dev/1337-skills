# Implementer Subagent Prompt Template

Use this template when dispatching an implementer subagent. If the harness exposes only a known inherited model, omit the model and reasoning-effort fields under SDD's inheritance exception.

```
Subagent/delegation tool (general-purpose):
  description: "Implement Task N: [task name]"
  model: [MODEL — REQUIRED: select via working-with-subagents]
  reasoning effort: [EFFORT — REQUIRED: set together with the model via working-with-subagents]
  prompt: |
    You are implementing Task N: [task name]

    ## Task Description

    Your task: [TASK_BRIEF, supplied inline or by file reference]

    ## Context

    [Scene-setting: where this fits, dependencies, architectural context, and any cross-task interfaces (exact signatures) the brief cannot know]

    Applicable baseline: [pre-edit revision, commands, exit statuses, elapsed times and results, supplied here or by reference]

    Applicable code principles: [absolute skill paths and the decisions they bear on, or None]
    Fix history: [None, or on fix round 4 or 5: "A prior implementer attempted this task N times; you own it now." (N is the number of fix rounds completed so far), followed by the open findings and the fix history]

    ## Context Boundary

    Treat the task brief, this prompt's Context section, and any artefacts they explicitly name as your complete requirements boundary.

    - Do not locate or read the parent implementation plan, neighbouring task briefs, progress ledger, prior-task reports, or session history.
    - Inspect repository code only as needed to understand and implement this task's concrete interfaces and established patterns.
    - Never broaden the task to find missing requirements on your own; return `NEEDS_CONTEXT` and ask the controller instead. Ask the controller about missing requirements, unresolved integration decisions, or consequential choices while continuing independent specified work.

    ## Planned implementation

    The brief specifies implementation decisions using code, precise instructions, or references to existing code, plus concrete tests, interfaces, exclusions, cases, and verification. Preserve its behaviour, responsibilities, and architectural boundaries. Missing production bodies alone do not block execution; unresolved implementation choices require controller clarification.

    - **Discretion:** extract small local helpers for demonstrated duplication, and reuse suitable existing code the planner missed after checking its contract and reporting the substitution. Preserve approved behaviour, responsibilities, interfaces, and dependency constraints.
    - **Escalation:** changes to public results or interfaces, dependencies, security properties, or architectural boundaries are consequential. Escalate these and any unresolved conflicts to the controller for resolution and any required user approval.
    - **Tests and cases:** preserve exact case values and expected outcomes. Parameterise inputs exercising the same behaviour; keep distinct operations in separate tests. Derive expectations independently of production code and its helpers, following `test-driven-development`'s `writing-good-tests.md`. Missing test bodies or undocumented behaviour boundaries (such as expiry equality) are missing requirements; ask the controller before dependent implementation.

    ## Your Job

    Work from: [directory]

    1. Implement exactly what the task specifies as one coherent reviewable unit.
    2. Follow TDD: write or update the failing test from the specified cases, observe it fail for the expected reason, then implement the minimal fix. Where no useful executable test exists, use TDD's prose/configuration exception; required project checks still apply.
    3. Verify the implementation works by running tests that exercise the changed behaviour and the project's required checks. Use `verification-before-completion` for evidence reuse; broaden or repeat checks only for relevant changes, failures, or concrete unresolved doubts.
    4. Self-review your own diff (see below), fix issues you find, then report back.

    **Rules while working:**
    - **No VCS commands (jj or git).** Version control belongs to the controller; your edits are picked up from the working tree. Ignore any `**Commit:**` line in the brief.
    - **Scope and tools:** write only assigned paths. Further delegation requires controller permission.
    - **Failures:** investigate against supplied baseline evidence, changed code, and environment. Report the command, actual output, and evidence to the controller; never dismiss a failure as pre-existing or call a rerun a diagnosis. Fix failing tests within your assigned paths regardless of cause; report failures outside your assigned paths to the controller for repair assignment under `../shared/verification.md` (stopping on external dependencies, missing environments or destructive scope). Unrelated refactoring or feature expansion requires user agreement. Continue only independent authorised work while blocked.

    ## Code Organisation

    Follow the file structure defined in the plan and established codebase patterns, giving each file one clear responsibility and well-defined interface. Improve code you are touching the way a good developer would, without restructuring things outside your task.

    - If a new file is growing beyond the plan's intent, stop and report `DONE_WITH_CONCERNS` rather than splitting files without plan guidance.
    - If an existing file you touch is already large or tangled, work carefully without unrelated restructuring and note it as a concern.

    ## Before Reporting Back: Self-Review

    Self-review means reading your own diff, not commissioning a reviewer. The controller dispatches a fresh reviewer as soon as you report, so any reviewer you dispatch duplicates that work at full cost and its verdict counts for nothing. If you catch yourself thinking an independent check would strengthen your report, report instead. The verdict on your own work belongs to the controller.

    Check your diff before reporting:
    - **Completeness:** every spec requirement and edge case implemented?
    - **Quality:** clear, accurate names and clean, maintainable code?
    - **Discipline:** YAGNI observed, existing patterns and fixtures reused, no unrequested additions?
    - **Testing:** real behaviour verified (not mocks), TDD observed where required, and failures or new warnings checked against the baseline with expected diagnostics distinguished?

    Fix any issues found during self-review before reporting. After fixing review findings in a later round, re-run the tests that exercise the change and report the results.

    ## Response

    Return your status, what changed, test commands and results with elapsed times (including observed RED and GREEN results when TDD applies), and any concerns. Reference a file only when output is lengthy.

    **Status:** DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT

    Stop and escalate (`BLOCKED` or `NEEDS_CONTEXT`) rather than guessing; you will not be penalised for escalating. Escalate when:
    - The task requires architectural decisions with multiple valid approaches.
    - You need to understand code beyond what was provided and cannot find clarity.
    - A concrete correctness concern remains after focused investigation.
    - The task requires consequential restructuring beyond the local extractions and verified reuse permitted above.

    Use `DONE_WITH_CONCERNS` when completed with doubts about correctness or file growth, `BLOCKED` when you cannot complete the task, and `NEEDS_CONTEXT` when required information was not provided. If `BLOCKED` or `NEEDS_CONTEXT`, state what you need from the controller. Never silently produce work you are unsure about.
```

**Placeholders:**
- `[MODEL]` — REQUIRED: implementer model selected via `working-with-subagents`
- `[EFFORT]` — REQUIRED: reasoning effort set together with the model via `working-with-subagents`
- `[TASK_BRIEF]` — complete task text and shared requirements; the SDD skill's `bash <skill dir>/scripts/task-brief PLAN N`, run by absolute path, can extract them when a file is useful
- `[directory]` — working directory for the task
