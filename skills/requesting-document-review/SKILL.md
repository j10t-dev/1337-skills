---
name: requesting-document-review
description: Use when a design or implementation-plan document has been written and needs an independent review before proceeding
---

# Requesting a document review

Use [review selection](../shared/review.md) after self-check. A written full-path design is reviewed by default unless the user waives it. A plan or outline is reviewed only when the user asks or a specific uncertainty could invalidate dependent work; name that decision and the work that depends on it. If no independent review is needed, the caller continues within user approval.

## Review one revision

1. Assign one fresh read-only reviewer under [using-skills](../using-skills/SKILL.md) or use `council` when selected. Pass identical requirements and the appropriate filled template, with absolute paths and no session history. No edits or further delegation.

   - `design`: `brainstorming`'s `design-document-reviewer-prompt.md`. Resolve `[DESIGN_FILE_PATH]` to the document under review and `[TEMPLATE_FILE_PATH]` to the same skill's `design-document-template.md`, so the reviewer checks headings against the template rather than from memory. Supply the user's request, agreed clarifications and any design decisions the user has already approved as `[APPROVAL_CONTEXT]` so review can catch added scope before approval. The approved design remains the source of truth.
   - `plan`: `writing-plans`'s `plan-document-reviewer-prompt.md`. Resolve `[PLAN_FILE_PATH]` to the document under review and `[DESIGN_FILE_PATH]` to the design the plan must align with. Use the approved design for every executable plan.

   Instruct each reviewer to return only Status, Issues, Planning questions (design reviews), and Recommendations in its response, read-only and without further delegation. Do not create review files.

   For a chat outline supply the exact text inline, omit inapplicable paths and include the agreed scope and any existing design instead of inventing a design path. The executable plan always needs its approved design.

2. Check every required response for a valid status and complete findings. Retain valid responses for this revision. Diagnose missing or malformed results, reconcile worker state and retry only that reviewer once on identical inputs. After two consecutive failures for that reviewer return **unavailable** with the gap. Failed attempts consume no completed round. Never silently drop a provider.
3. Count the completed round and triage under `receiving-code-review`. Verify every claim against the document. Resolve design questions answered by the request or repository. Settle minor calls in the design and report them. Ask the user about outstanding consequential decisions together, most important first. Require approval for material changes. Advisory suggestions alone never block.
4. Check the outcomes below **before** another dispatch. Correct verified defects in the operative requirements. A material revision, meaning one that changes what gets built or planned, invalidates previous approvals; a wording-only edit does not. If another round is needed use fresh reviewers and the revised text. After an outcome, a material revision that the user requests or approves starts a new review with its own round count when review selection still requires one.

## Return one outcome

- **Approved** when all required reviewers approve the current revision and no decision or blocker remains.
- **Converged** when every remaining objection was either rejected with evidence in an earlier round or resolved by a wording-only edit, and no blocker, decision or unreviewed material edit remains.
- **Unresolved** after three completed rounds whenever neither approval nor convergence applies. This includes a new objection first rejected in round three, an open question, a blocker or an unreviewed material edit. Report the evidence and pause the handoff. No fourth dispatch.
- **Unavailable** when a required response cannot be obtained as above, or at once when no subagent tool exists.

Only approved and converged permit the dependent handoff, subject to user approval. Otherwise report what is missing and pause dependent work until the user decides whether to proceed. Report rounds, individual statuses, fixes, minor calls, rejected findings with reasons and final outcome. Keep technical escalation within the same limits and honour explicit single-reviewer instructions.
