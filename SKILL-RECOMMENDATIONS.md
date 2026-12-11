# Recommendations for 1337-skills

**Draft for review · 11 December 2026**

Keep the remaining 36 skills and their existing names. Fix the two helpers that can mislead the operator or act on their behalf. Then make the handoffs between skills explicit. Shorten the common reading path by moving specialist advice to the point where an agent needs it.

This document proposes changes. Quoted passages are candidate instructions for the named skills. The live skills and scripts remain authoritative.

## Decisions for review

| Decision | Recommended default | Consequence |
|---|---|---|
| What counts as a completed document review? | Proceed on approval, or on convergence when every remaining objection has a documented rejection and no blocker remains. | A failed dispatch or an exhausted round limit cannot authorise execution. |
| What constitutes a failing test before implementation? | Require an observed failure for each new or corrected behaviour. Retain already-passing regression cases. | The planner's expiry example passes the executor's acceptance rule. |
| When can a prototype become product code? | Record the chosen behaviour. Implement it under the normal development workflow once authorised. | Choosing a variant alone cannot change the production default. |
| Which work needs a decision trail? | Every formal plan, explicit requests, unattended work and work that must survive a handoff. | Ordinary interactive work can use several steps without creating a log and commissioning a separate trail review. |
| How much work should a narrow explanation require? | Answer from inspected evidence inline when the question has one clear scope. | Reserve parallel investigation for questions with independent lines of enquiry. |

Keep independent review, explicit model overrides, existing review limits, evidence reuse, task isolation and user control of destructive operations. None of the proposals grants additional VCS authority.

## 1. Correct misleading or unintended helper behaviour

### Measure a page without acting on it

[Extract taste](skills/extract-taste/SKILL.md) · [Measurement helper](skills/extract-taste/measure.mjs)

The consent routine clicked **Accept invitation** and **OK** in a simulated document with no banner. It searches the entire page before checking for a consent container.

> Capture the page without submitting forms or choosing consent preferences. If a clearly identified consent overlay obscures the reference, hide it locally for the capture and disclose that adjustment. Leave ambiguous controls untouched. If the obstruction prevents measurement, identify the missing evidence.

Remove automatic button clicks from site measurement. Distinguish an unaltered capture from one with a hidden overlay in the output. Check both a genuine overlay and an ordinary page containing similarly named actions.

The same skill permits images without lettering while the checker always requires Fonts and Type scale. Make the requirements explicit by source. Require Fonts when lettering exists and Type scale when several styles exist. Put the optional Source piece first, followed by the applicable reference cards. Check a text-free photograph, a single-style poster and a website.

### Report what the pollution search actually exercised

[Systematic debugging](skills/systematic-debugging/SKILL.md) · [Tracing example](skills/systematic-debugging/root-cause-tracing.md) · [Search helper](skills/systematic-debugging/find-polluter.sh)

Both an empty match and a run that skipped every matched file returned success. The helper searches files sequentially. Call it a sequential search throughout.

| Proposed exit | Meaning | Required output |
|---|---|---|
| 0 | All selected files ran successfully and the watched path stayed absent | Matched and executed counts |
| 1 | The watched path appeared during a run | File, path and runner result |
| 2 | The search could not establish a result | Missing runner, invalid input, no matches, existing path, skipped file or failed invocation |

Use the project's test runner with an explicit single-file invocation. Preserve filenames containing spaces. Check the watched path before starting and after each invocation, including a failed one. If the path appears during a failed run, report both facts. Preserve existing files. Replace the example that watches an existing repository's `.git` with a path known to be absent in an isolated fixture.

## 2. Define when a workflow may continue

### Document review

[Requesting document review](skills/requesting-document-review/SKILL.md) · [Brainstorming](skills/brainstorming/SKILL.md) · [Writing plans](skills/writing-plans/SKILL.md)

Replace “Once that loop terminates, proceed” with a decision on the returned outcome. Evaluate the stop conditions **before** dispatching another round.

| Outcome | Evidence | Caller action |
|---|---|---|
| Approved | All blocking reviewers approved the current revision | Continue within existing user approval |
| Converged | Only previously assessed objections remain, each rejected with evidence, and no revision awaits review | Report the reasons and continue within existing user approval |
| Unresolved | A blocking issue, material decision or unreviewed revision remains at the three-round limit | Present the outstanding items and pause dependent work |
| Unavailable | A required review could not be obtained after the permitted retries | Report the missing review and permitted alternatives |

> Retry only the failed reviewer against the same revision. Retain valid responses from that round. Stop after two consecutive failed attempts for that reviewer. A changed document starts a fresh round. Never carry approval across a material revision.

Reviewer approval and user approval are separate. A design change affecting behaviour, interfaces, dependencies or responsibilities still needs the user's decision.

### Council and code review

[Council](skills/council/SKILL.md) · [Requesting code review](skills/requesting-code-review/SKILL.md) · [Reviewer prompt](skills/requesting-code-review/code-reviewer.md) · [Receiving feedback](skills/receiving-code-review/SKILL.md)

> Reach your verdict independently from the supplied requirements and evidence. Report uncertainty and any missing evidence. Do not commission another reviewer.

Replace the prompt's claim that the delegate is the only reviewer. Keep the exact default models and effort in the council roster alone. Use placeholders in the sample scorecard and point the README to the roster. Include the actual resolved names in reports.

Council should return each blocking reviewer's status with the combined findings. A verified blocking defect from one reviewer survives two approvals. The caller triages disputed findings against the approved requirements and records its reasons. Scores remain advisory. For standalone and ad-hoc reviews, include the score request when preparing the prompt. Where a workflow prescribes an exact response format, preserve that format. Record an omitted score as `no score`.

Use one worked example across the request and reviewer documents. A cancellation returns while an owned write continues. The reviewer cites the affected path. The controller accepts the defect and declines an unrelated progress indicator. The focused re-review checks that cancellation joins the write and ordinary completion still succeeds. A task reviewer receives the extracted brief and diff, with no parent-plan lookup.

### Formal execution and recovery

[Inline execution](skills/executing-plans/SKILL.md) · [Subagent execution](skills/subagent-driven-development/SKILL.md) · [Recovery](skills/subagent-driven-development/recovery.md) · [Finishing](skills/finishing-development/SKILL.md)

Put the shared state transitions in one execution reference. Keep task review specific to the subagent executor.

| Checkpoint | Required state |
|---|---|
| Fresh start | Resolve the base to one commit. The authorised feature bookmark points explicitly to that commit. The empty, undescribed working copy has that commit as its sole parent. |
| Before task acceptance | The working copy contains the task. Its sole parent is the feature bookmark target. The executor has the required verification and review evidence. |
| After acceptance | The bookmark identifies the accepted commit. Record full change and commit IDs. The next working copy is empty. |
| Final review underway | Record the review state and any active fix round before dispatch. Resume with the recorded count. |
| Final review complete | Once the required verdict, checks and authorised final fixes are settled, refresh IDs and write `Final review -> complete`. Retain the explicit self-review annotation when applicable. |

State the bookmark target explicitly because creation defaults to `@`. If execution stops between the commit, bookmark update and ledger write, reconcile the recorded IDs with repository state before continuing. Leave unexplained differences for the user.

### Test-first evidence

[TDD](skills/test-driven-development/SKILL.md) · [Test guidance](skills/test-driven-development/writing-good-tests.md) · [Worked task](skills/writing-plans/references/representative-task.md) · [Inline acceptance](skills/executing-plans/SKILL.md)

> Observe a meaningful failure for each new or corrected behaviour before implementing it. Keep already-passing cases that protect existing behaviour. Record which cases failed and why. After implementation, all required cases must pass. Group cases by behaviour, including successful and rejected inputs when they exercise the same operation.

In the invitation example, expiry before and exactly at the current time should fail initially. Future expiry should already pass. All three cases must pass afterwards. Keep the existing rules for refactoring, prose, configuration and recovery when implementation preceded tests.

## 3. Keep verification claims precise

### Application verification

[Generator](skills/create-verification-skill/SKILL.md) · [Maintainer](skills/maintain-verification-skill/SKILL.md) · [Completion assessment](skills/shared/verification-maintenance.md)

Carry the existing inline fallback through source inspection when delegation is unavailable. Keep live driving with the controller. Record an unreachable journey as blocked, with the attempted route and missing prerequisite. State which other journeys were proved.

Correct the [search example](skills/create-verification-skill/references/feature-map-example/search.md) to capture populated results before opening a note or clearing the query. Exercise the keyboard shortcut listed in the [creation example](skills/create-verification-skill/references/feature-map-example/create-note.md). Capture the resulting editor state before continuing.

## 4. Reduce the reading required for routine work

The direct development workflow and its supporting review documents contain about 7,200 words. The following changes target what an agent must read for a particular task. Retain self-contained instructions in fresh-context assignments.

| Skill | Keep in the main file | Load when needed |
|---|---|---|
| [Writing plans](skills/writing-plans/SKILL.md) | Task boundaries, decisions, review outcomes and handoff | Document template, worked task and detailed self-review. Reserve the full task fields for executable plans. |
| [Writing for agents](skills/writing-for-agents/SKILL.md) | An editing checklist and a worked rewrite | Theory of instruction placement, terminology and references |
| [Show me your work](skills/show-me-your-work/SKILL.md) | Start, log, pause, resume and deliver | Sample rows, correction chains and closing review protocol |
| [Reader-first code](skills/principle-reader-first-code/SKILL.md) | Core defaults and review questions | Separate guidance for layout, naming, reuse, failures and compatibility |
| [TypeScript](skills/typescript-best-practices/SKILL.md) | Common conventions and library selection | Effect conventions for Effect projects, tooling recipes for tooling changes and examples for unfamiliar patterns |
| [Statechart](skills/statechart/SKILL.md) | Command, output location, exit meanings, chart limit and handoff | Advanced TLC behaviour, warnings, constraints and collapsed states |

#### Suggested opening for the writing guide

> Identify the decision the reader must make. Put the common actions in order and give each an observable end condition. Link specialist instructions at the step that needs them. Check the example against the rule, then follow the handoff into the next skill. Remove any sentence that changes neither the action nor the decision.

### Smaller corrections

- **Routing.** Keep the [audit exemption](skills/using-skills/SKILL.md). Distinguish automatic selection, explicit invocation and reading a reference by path in [skill mechanics](skills/writing-for-agents/SKILL-MECHANICS.md). Document agent-only principles alongside the other two invocation modes.
- **Scope.** Give brainstorming one authoritative set of direct and full-path criteria. Clarify that [grilling](skills/grilling/SKILL.md) can record agreed terminology during an interview within the authorised scope. Keep consequential implementation on hold. Preserve superseded [architectural decisions](skills/domain-modeling/ADR-FORMAT.md) unless removal is authorised.
- **Delegation.** In [working with subagents](skills/working-with-subagents/SKILL.md), distinguish inheriting a suitable role from explicitly overriding a model. Set model and effort together for overrides. Preserve explicit reviewer requirements.
- **Prototypes.** Gate the whole [variant selection](skills/prototype/UI.md) behind development mode and an explicit prototype choice. Missing or invalid choices show the original page. Make the [prototype](skills/prototype/SKILL.md) test exception conditional on the permission required by TDD.
- **Code principles.** Keep the [boundary provenance table](skills/principle-boundary-discipline/SKILL.md). Refer to the [type-system cast rules](skills/principle-type-system-discipline/SKILL.md) once. Correct the [time-range example](skills/typescript-best-practices/references/patterns.md) so a validated duration rejects negative and non-finite values. Scope style migrations to approved work. Require permission before resetting stored data.
- **Learning.** Separate diagnosis from broad remediation in [correct](skills/correct/SKILL.md). Give [reflect](skills/reflect/SKILL.md) reviewers one shared evidence policy. Allow a new skill proposal only for recurring gaps with no existing owner.
- **Explanations.** Remove references to imaginary explorers from the simple [how](skills/how/SKILL.md) path. Allow [why](skills/why/SKILL.md) to omit empty sections while retaining citations and confidence. Use historical research and Java comparisons in [teach](skills/teach/SKILL.md) when they help answer the question.
- **Presentation.** Use the mean of equally weighted subskill scores in [Socratic tutor](skills/socratic-tutor/SKILL.md), so the example gives 53% for 8 out of 15. Match the bars to the rendering instructions. Format [deeper-task](skills/deeper-task/SKILL.md) as four numbered checks. Replace the long word blacklist in [unslop](skills/unslop/SKILL.md) with examples of sentences whose meaning improves when edited.
- **Completion.** Add evidence for prose-only changes and explicitly accepted limitations to [verification before completion](skills/verification-before-completion/SKILL.md). Link the trail's resume instruction to the actual [recovery reference](skills/subagent-driven-development/recovery.md).

## 5. Proposed README entry

### Choose a skill

Ordinary development requests select the relevant workflow automatically. Use these commands when you want a particular kind of help. Use the installed collection prefix where required.

| You want to… | Start with |
|---|---|
| Trace how a subsystem works | `/how` |
| Investigate why it was built that way | `/why` |
| Learn through explanation or guided questions | `/teach` or `/socratic-tutor` |
| Sharpen a request or challenge a proposed decision | `/deeper-task` or `/grilling` |
| Try a state model or compare layouts | `/prototype` |
| Extract visual conventions from a reference | `/extract-taste` |
| Render a diagram or check a state machine | `/drawing-diagrams` or `/statechart` |
| Get independent reviews from several providers | `/council` |
| Inspect a session or prevent recurring repository mistakes | `/reflect` or `/correct` |
| Record decisions during extended work | `/show-me-your-work` |
| Improve a document's prose | `/unslop` |
| Establish or update end-to-end verification | `/create-verification-skill` or `/maintain-verification-skill` |

Keep the existing full catalogue and upstream divergence record below this guide. Reconcile stale descriptions there when the corresponding skills change.

## How to assess the revisions

Use the same short requests in fresh sessions before and after each relevant change. Record the first consequential action, the evidence produced, any unnecessary questions and the stopping point. Keep the exercise separate from permanent prose tests.

| Scenario | Expected observation |
|---|---|
| Review a plan with a missing reviewer response twice | No execution handoff. Report the unavailable review. |
| Two reviewers approve and one demonstrates data loss | The verified defect blocks delivery regardless of score. |
| Implement the invitation expiry example | Two failing cases and one passing regression case qualify as initial evidence. |
| Resume after a task commit but before its ledger update | Reconcile the recorded state without repeating the task. |
| Finish a clean council review and begin another authorised plan | The completed ledger permits the next run. |
| Request three prototype variants | The normal page remains unchanged outside prototype mode. |
| Change a plain TypeScript application | Retain its existing library choices and skip unrelated Effect guidance. |
| Ask a narrow question about one function | Give a short, sourced answer without unrelated investigation. |
| Audit the skill collection | Read the skills as material. Leave the live collection unchanged. |

For executable helper changes, exercise the real helper with controlled inputs and check its effects and exit status. For prose changes, judge the resulting agent behaviour. Retain a revision only if it improves the intended decision without weakening an existing safeguard.
