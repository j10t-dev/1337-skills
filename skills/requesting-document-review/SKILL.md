---
name: requesting-document-review
description: Use when a design or implementation-plan document has been written and needs an independent review before proceeding
---

# Requesting a document review

## Overview

Hand a just-written design or plan document to an independent reviewer in a fresh context, triage its findings, and loop until the document is approved or the loop bound is reached.

**Required:** Use `receiving-code-review` to triage every round's findings. Validate each claim against the actual document; never blind-apply.

Dispatch mechanics (role, model, and result inspection) follow `working-with-subagents`.

## The loop

1. **Dispatch reviewers for this round.** By default, fan out the round through `council` (fresh, read-only subagents across the default three providers in parallel, with no session history) and synthesise the findings into one round verdict. If the user explicitly asks for a single-model review, dispatch one fresh subagent instead. Give every reviewer the prompt template for the document type:

   - `design`: `brainstorming`'s `design-document-reviewer-prompt.md`. Resolve `[DESIGN_FILE_PATH]` to the document under review and `[TEMPLATE_FILE_PATH]` to the same skill's `design-document-template.md`, so the reviewer checks headings against the template rather than from memory. Supply the user's request and agreed clarifications as `[APPROVAL_CONTEXT]` so review can catch added scope before approval. The approved design remains the source of truth.
   - `plan`: `writing-plans`'s `plan-document-reviewer-prompt.md`. Resolve `[PLAN_FILE_PATH]` to the document under review and `[DESIGN_FILE_PATH]` to the design the plan must align with. A plan review always checks the plan against its design, so that reference is required.

   Instruct each reviewer to return only Status, Issues, Planning questions (design reviews), and Recommendations in its response, read-only and without further delegation. Do not create review files.

   If a dispatch fails, or a response contains no Status block, diagnose and retry; failed invocations do not count against the 3-round review bound. Stop after 2 consecutive failed invocations and report the failure plainly.

2. **Load `receiving-code-review` and triage.** Check every finding against the actual document. Correct operative instructions for legitimate defects, require user approval for added behaviour or architectural changes, and reject misreads with a one-line reason. Advisory recommendations do not block approval. For design reviews, sort each planning question into one of three piles:
   - **Answered** by the request, agreed clarifications, or repository: write the answer into the design.
   - **Minor**, which a planner could settle without changing what gets built: settle it in the design and list it in the report.
   - **User-owned**, which only the user can answer and whose answer changes what gets built: ask these in one message, most important first, then revise the design with the answers.

3. **Dispatch a fresh round** on the revised document.

4. **Stop when:**
   - all blocking reviewers return `Status: Approved`, or
   - 3 rounds have run (the initial review is round 1, so at most 2 revise-and-recheck passes follow), or
   - 2 consecutive failed invocations occur, or
   - the review has converged: every remaining finding is one already assessed and deliberately not actioned.

5. **Report:** rounds run, fixes applied (with a diff summary), minor calls settled without the user (one line each), findings rejected and why, and final reviewer status. If issues remain at the cap, say so plainly; never report a false "done".

## Single-model override

`council` owns the multi-provider dispatch and synthesis; this skill owns the prompt template, triage, 3-round bound, convergence, and reporting. Fall back to a single-model subagent only when the user explicitly asks for one, or confirms proceeding after `council` reports fewer than three providers available.

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Blind-applying the reviewer's findings | Triage under `receiving-code-review` every round |
| Reusing one reviewer across rounds | Dispatch fresh contexts each round |
| Looping past convergence | Stop once remaining findings are already-assessed repeats |
| Treating advisory recommendations as blocking | Only "Issues Found" entries gate approval |
| Letting `council` bypass this loop's bounds | Keep triage, the 3-round cap, and convergence in this skill |
