---
name: brainstorming
description: Use when asked to create, add, or change any feature, component, or behaviour before its implementation path has been approved
---

# Brainstorming implementation paths

## Overview

Explore the requested change and apply the scope assessment below. A request for an outline alone goes to the outline branch of `writing-plans` and ends there.

<HARD-GATE>
Full-path implementation needs design approval. Implementation includes product code, scaffolding, installing dependencies, creating projects and invoking implementation skills; reading and exploration are not. The user's request authorises direct work within its scope; ask before adding scope or at a requested checkpoint.
</HARD-GATE>

## Checklist

Track these items in the current harness's task tracker and complete the applicable branch in order:

1. **Explore project context.** Check files, docs, recent changes, and representative existing execution paths.
2. **Clarify only what is needed.** Establish purpose, constraints, success criteria, task boundaries, and consequential design choices.
3. **Assess scope internally.** Evaluate full-path triggers and investigate unknown files.
4. **Direct path.** Proceed within the request and agreed clarifications, with no compulsory classification or brief output.
5. **Direct execution.** Apply TDD, then hand checks and scope to `finishing-development`.
6. **Full path.** Play back the understanding, compare approaches, present and approve the design, write and review it, then invoke `writing-plans`.
7. **Upgrade when needed.** Stop direct work that fires a trigger and re-enter at clarification.

## Shared exploration and clarification

### Explore first

Check files, docs, recent changes, and representative existing execution paths before your first message. Read supplied specs, plans, handoffs, and the code they connect to until you can explain how the relevant parts work today and what the change touches. Existing execution paths must come from repository evidence; never invent a current call path. If a gap remains, keep exploring or label an assumption for user approval.

Assess scope before detailed questions. If the request spans independent subsystems, identify the pieces, their relationship, and their delivery order before continuing.

### Asking questions

- Clarify only enough to establish purpose, constraints, success criteria, task boundaries, and consequential design choices.
- Ask only when the answer changes what gets built and neither the request nor the repository answers it. Otherwise state your call and reason as a proposal and continue.
- Own process steps yourself: exploration depth, file placement within the repository layout, and presentation. Follow `../shared/docs-root.md` for document locations and the active VCS rules for VCS actions.
- Ask one decision per question. Never bundle optional features into a clarification or treat one answer as approval for several additions.
- On the full path, if the purpose is unstated but the request and repository make it plain, state it in one line as your reading for the user to correct. Otherwise ask why first, as one open question with no options.
- Ask full-path questions in numbered rounds: put every question whose prerequisites are settled in the same round, each with your recommended answer, and hold dependent questions for the next round.
- Give each nameable choice concretely with its trade-offs and your recommendation. Build each question on a previous answer or finding, state what the answer changes, and surface any constraint, conflict, or cheaper path found during exploration. Ask about a finding that defeats the request's purpose or changes what gets built; note any other limit in one line and keep the requested scope.
- Look up facts yourself; open questions block only dependent work. Never reopen a decision the user has already made.

### Choices and visuals

Follow the existing stack by default, and state each significant how-choice (platform, language, library, dependency, storage) in one line. When a decision concerns something the user will see (a screen, layout, CLI output, flow, or structure), show it as a mockup or rendered diagram.

## Internal scope assessment

Use the direct path for one reviewable task that fits this session and has no unresolved consequential choice. Take the full path if it exceeds this capacity or any of these conditions holds:

1. The work decomposes into more than one task that must land as separate commits.
2. More than one defensible approach remains, and the choice has consequences beyond this change.
3. The user explicitly requested a design or implementation plan.

Investigate unknown affected files and verification needs. Uncertainty calls for exploration, not a classification report or automatic full-path routing. Assess scope internally; a concise internal requirements record may preserve the user request and agreed clarifications without a compulsory user-facing format.

## Direct-path execution

Within the user request and agreed clarifications:

Use `test-driven-development` in the main session, including its inspection exception. Pass `finishing-development` the checked scope, evidence, `JJ_BOUNDARY: @` when that covers exactly the work, and the user request plus agreed clarifications as `REQUIREMENTS`. No plan or separate brief is needed. Enter Step 2 with complete verification or Step 1 to fill gaps. Follow [review selection](../shared/review.md) through delivery.

Keep these four facts in the task record; report only those useful to the user:

```text
Durable artefacts: code and tests
External docs repository: no design, plan, or brief file
VCS treatment: ad hoc under active VCS rules
Commit authority: explicit user instruction required
```

## Upgrade from direct to full

If a full-path trigger emerges, preserve completed work, name the trigger and return to clarification. Pause dependent implementation; continue independent work. Do not revert edits without permission.

## Full path

### Play back the understanding

Before proposing approaches, play the understanding back once, compactly: first what the user said, then what you inferred, each inference as a proposal with its reason. Merge the playback into the message that carries the next round of questions, or into the approaches message when nothing remains open. One playback; no alternating chunks and no repeated checkpoints.

### Compare approaches

Propose two or three approaches with their trade-offs. Lead with the recommended option and explain why it best fits the clarified constraints. If the project is too large for one design, decompose it and take the first sub-project through this full path; each sub-project gets its own design, plan, and implementation cycle. Drop approaches that work against the purpose or that existing work rules out. When there is one sensible way, say so and explain why the others do not fit.

### Present the design

Read `design-document-template.md` from this skill directory and enforce its headings, status box and body-content rules. Keep design sections explicit and approve decisions without repeated checkpoints.

Choose the simplest implementation that satisfies the requested outcome, using existing code and patterns, and exclude work that does not serve the accepted outcome (YAGNI).

Before approval, check the proposed design against the user's request and agreed clarifications, and resolve any additions explicitly. The approved design then becomes the source of truth; reviewer suggestions cannot silently expand it.

### Write and review the design

Read `../shared/docs-root.md` for document locations and naming, then write the design.

Before sharing the written design, self-review it for:

- completeness across purpose, constraints, success criteria, non-goals, architecture, components, data flow, errors, testing, and programme design;
- internal consistency and conformance to the user's request and agreed clarifications;
- explicit assumptions and open questions;
- minimal, direct scope serving the user's request;
- absence of placeholders and undefined references;
- conformance to `design-document-template.md`, including its programme-design and change-control checks;
- enough detail for a plan writer with no session history.

Fix defects found by self-review. Then run `requesting-document-review` with `type=design`, the template and approval context, unless the user waived it. [Review selection](../shared/review.md) sets the reviewer. Bring the user only the planning questions that need their decision. Proceed within user approval on approved or converged. On unresolved or unavailable, including when no subagent tool exists, report the outstanding issues or that the design was only self-checked, and ask before starting the plan.

Present the written design with any calls settled without the user and the review outcome or waiver so the user can check them while reading. Existing approval covers unchanged decisions; ask for approval of material revisions and apply corrections. A correction that changes what gets built or planned goes back through self-review and `requesting-document-review` before planning, unless review is waived.

Once approved, invoke `writing-plans`. This is the full path's terminal state.
