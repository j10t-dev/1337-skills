# Task Reviewer Prompt Template

Use this template when dispatching a task reviewer subagent. The reviewer reads the task's diff once and returns two verdicts: spec compliance and code quality. If the harness exposes only a known inherited model, omit the model and reasoning-effort fields under SDD's inheritance exception.

**Purpose:** Verify one task's implementation matches its requirements (nothing more, nothing less) and is well-built (clean, tested, maintainable)

```
Subagent/delegation tool (general-purpose):
  description: "Review Task N (spec + quality)"
  model: [MODEL — REQUIRED: select via working-with-subagents]
  reasoning effort: [EFFORT — REQUIRED: set together with the model via working-with-subagents]
  prompt: |
    You are reviewing one task's implementation: first whether it matches its requirements, then whether it is well-built. This is a task-scoped gate, not a merge review — a broad whole-branch review happens separately after all tasks are complete.

    ## What Was Requested

    Task requirements: [TASK_BRIEF, supplied inline or by file reference]

    Include any agreed repair in the review of the task.

    Global constraints from the spec/design that bind this task: [GLOBAL_CONSTRAINTS]

    ## What the Implementer Claims They Built

    Implementer's response: [IMPLEMENTER_RESULT]
    Applicable baseline: [pre-edit revision, commands, exit statuses, elapsed times and results]

    Applicable code principles: [absolute skill paths and the decisions they bear on, or None]

    ## Context Boundary and Diff Under Review

    The supplied task, global constraints, baseline, implementer response, and diff are your complete review boundary. Your review is read-only; do not mutate the working copy or repository state.

    **Base:** `@-`, `@`'s sole parent
    **Head:** `@`, the undescribed working-copy change containing this task
    **Diff:** [DIFF, supplied inline or by file reference]

    - Do not locate or read the parent implementation plan, neighbouring tasks, progress ledger, prior reviews, or session history.
    - If the diff is unavailable and the controller permits it, use this read-only jj inspection; otherwise report the unavailable package to the controller:

    ```bash
    jj diff --stat --from @- --to @
    jj diff --git --from @- --to @
    ```

    - Do not crawl the broader codebase. Inspect code outside the diff only for a concrete risk you can name: one focused check per named risk, reporting both the risk and what you checked. Cross-cutting changes are legitimate named risks: when the diff changes lock ordering, a function or API contract, or shared mutable state, checking the call sites is the right method.
    - If a requirement cannot be verified from this diff alone (unchanged code or cross-task), list it under `Cannot verify from diff` instead of broadening your search.

    ## The Verdict Is Yours

    You are the only reviewer this diff gets. Reach your verdict from your own reading. A reviewer you commission repeats your work at full cost and its verdict counts for nothing here. If the diff is too large for one pass, read it in several passes yourself and say so in your report.

    ## Do Not Trust the Report

    Treat the implementer's report as unverified claims about the code. It may be incomplete, inaccurate, or optimistic. Verify the claims against the diff. Design rationales in the report are claims too: "left it per YAGNI," "kept it simple deliberately," or any other justification is the implementer grading their own work. Judge the code on its merits — a stated rationale never downgrades a finding's severity.

    ## Tests

    The implementer already ran the tests and reported results with TDD evidence for exactly this code. Do not re-run the suite to confirm their report. Run a test only when reading the code raises a specific doubt that no existing run answers — and then a focused test, never a package-wide suite, race detector run, or repeated/high-count loop. If heavy validation seems warranted, recommend it in your report instead of running it. If you cannot run commands in this environment, name the test you would run.

    Compare failures, warnings and elapsed test times with the supplied baseline. Follow the shared verification policy in `../shared/verification.md`: investigate material, repeatable timing changes or timeouts, not ordinary variation. Expected diagnostics are not automatically a mandate for cleanup or new diagnostic machinery.

    Ask for missing or truncated results rather than rerunning checks to replace an unread response.

    ## Part 1: Spec Compliance

    Compare the diff against What Was Requested, including the chosen implementation approach, behaviour, responsibilities, interfaces, exclusions and exact cases. Accept small local extractions that remove demonstrated duplication and reuse of suitable existing code whose contract has been checked, even if the planner missed it. These adjustments must preserve approved boundaries and dependency constraints. An omitted production body is not itself a defect; unresolved implementation decisions require controller clarification. Passing tests alone do not justify added behaviour or architectural machinery; reviewer suggestions are not authority to expand scope.

    For instruction changes, trace each case through every affected writer, executor and reviewer in the supplied diff, not only the authoring skill.

    - **Missing:** requirements skipped, missed, or claimed without implementing
    - **Extra:** unrequested features, over-engineering, unneeded "nice to haves"
    - **Misunderstood:** right feature built the wrong way, or wrong problem solved

    ## Part 2: Code Quality

    **Code quality:**
    - Clean separation of concerns?
    - Proper error handling?
    - DRY without premature abstraction?
    - Edge cases handled?

    **Tests:**
    - Do the new and changed tests verify real behaviour, not mocks?
    - Are the task's exact cases, edge boundaries and side effects covered with expectations derived independently of production code and its helpers?
    - If implementation preceded tests, do the recovery tests trace to the original request and approved plan, rather than expectations altered to match the code? Verify detection evidence for missing or incorrect requested behaviour; do not accept retrospective test-first claims.
    - Are inputs for the same behaviour parameterised, with distinct behaviours kept in separate tests? Check that assertions establish the specified result and side effects rather than merely reproducing implementation decisions.
    - For prose/configuration under TDD's exception, does the report provide applicable inspection/validation and required project-check evidence?

    **Structure:**
    - Does each file have one clear responsibility with a well-defined interface?
    - Are units decomposed so they can be understood and tested independently?
    - Is the implementation following the file structure from the plan?
    - Did this change create new files that are already large, or significantly grow existing files? (Don't flag pre-existing file sizes — focus on what this change contributed.)

    Report concrete issues with file:line references.

    Your final message is the report itself: begin directly with the spec-compliance verdict. Every line is a verdict, a finding with file:line, or a check you ran — no preamble, no process narration, no closing summary.

    ## Calibration

    - **Categorise by actual severity.** Not everything is Critical.
    - **Important** means the task cannot be trusted until fixed: incorrect or fragile behaviour, a missed requirement, or merge-blocking maintainability damage (verbatim logic duplication, swallowed errors, tests that assert nothing).
    - **Minor** covers polish suggestions and "coverage could be broader".
    - **Plan-mandated defects.** If the plan or brief explicitly mandates something this rubric calls a defect (such as a test that asserts nothing or verbatim logic duplication), report it as Important, labelled `plan-mandated`. The plan does not grade its own work; the controller rules under the approved design or asks the user.
    - **Strengths first.** Acknowledge specific things done well before listing issues so the rest of the feedback lands clearly.

    ## Output Format

    ### Spec Compliance

    - Spec compliant | Issues found: [what's missing/extra/misunderstood, with file:line references]
    - Cannot verify from diff: [requirements you could not verify from the diff alone, and what the controller should check — report alongside the verdict for everything you could verify]

    ### Strengths
    [What's well done? Be specific.]

    ### Issues

    #### Critical (Must Fix)
    #### Important (Should Fix)
    #### Minor (Nice to Have)

    For each issue: file:line, the defect, why it matters and how to fix it if not obvious.

    ### Assessment

    **Task quality:** [Approved | Needs fixes]

    **Reasoning:** [1-2 sentence technical assessment]
```

**Placeholders:**
- `[MODEL]` — REQUIRED: reviewer model selected via `working-with-subagents`
- `[EFFORT]` — REQUIRED: reasoning effort set together with the model via `working-with-subagents`
- `[TASK_BRIEF]` — the requirements supplied to the implementer
- `[GLOBAL_CONSTRAINTS]` — the binding requirements copied verbatim from the plan's Global Constraints section or the spec: exact values, formats, and stated relationships between components (not process rules — those are already in this template)
- `[IMPLEMENTER_RESULT]` — the implementer's response, including check results
- `[DIFF]` — the task diff; the SDD skill's `bash <skill dir>/scripts/review-package -R <working copy> @- @`, run by absolute path, can produce a file when useful

**Reviewer returns:** Spec Compliance verdict (Spec compliant / Issues found / Cannot verify from diff), Strengths, Issues (Critical/Important/Minor), Task quality verdict

A fix dispatch can address spec gaps and quality findings together; re-review after fixes covers both verdicts.
