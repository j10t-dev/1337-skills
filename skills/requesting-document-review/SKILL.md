---
name: requesting-document-review
description: Use when a design or implementation-plan document has been written and needs an independent review before proceeding
---

# Requesting a document review

Use [review selection](../shared/review.md) after self-check. Proposals are intermediate. If no independent review is needed, the caller continues within user approval. For a required review identify the requested decision or the specific uncertainty and dependent work.

## Review one revision

1. Assign one fresh read-only reviewer under [using-skills](../using-skills/SKILL.md) or use `council` when selected. Pass identical requirements and the appropriate filled template, with absolute paths and no session history. No edits or further delegation.

   - `design`: `brainstorming`'s `design-document-reviewer-prompt.md`. Resolve `[DESIGN_FILE_PATH]` to the document under review and `[TEMPLATE_FILE_PATH]` to the same skill's `design-document-template.md`, so the reviewer checks headings against the template rather than from memory. Supply the user's request and agreed clarifications as `[APPROVAL_CONTEXT]` so review can catch added scope before approval. The approved design remains the source of truth.
   - `plan`: `writing-plans`'s `plan-document-reviewer-prompt.md`. Resolve `[PLAN_FILE_PATH]` to the document under review and `[DESIGN_FILE_PATH]` to the design the plan must align with. Use the approved design for every executable plan.

   Instruct each reviewer to return only Status, Issues, Planning questions (design reviews), and Recommendations in its response, read-only and without further delegation. Do not create review files.

   For a chat outline supply the exact text inline, omit inapplicable paths and include the agreed scope and any existing design instead of inventing a design path. The executable plan always needs its approved design.

2. Check every required response for a valid status and complete findings. Retain valid responses for this revision. Diagnose missing or malformed results, reconcile worker state and retry only that reviewer once on identical inputs. After two consecutive failures for that reviewer return **unavailable** with the gap. Failed attempts consume no completed round. Never silently drop a provider.
3. Count the completed round and triage under `receiving-code-review`. Verify every claim against the document. Resolve design questions answered by the request or repository. Settle minor calls in the design and report them. Ask the user about outstanding consequential decisions together, most important first. Require approval for material changes. Advisory suggestions alone never block.
4. Check the outcomes below **before** another dispatch. Correct verified defects in the operative requirements. A revision invalidates previous approvals. If another round is needed use fresh reviewers and the revised text.

## Return one outcome

- **Approved** when all required reviewers approve the current revision and no decision or blocker remains.
- **Converged** when only previously assessed objections remain, each rejected with evidence, and no blocker, decision or unreviewed edit remains.
- **Unresolved** after three completed rounds whenever neither approval nor convergence applies. This includes a new objection first rejected in round three, an open question, a blocker or an unreviewed edit. Report the evidence and pause the handoff. No fourth dispatch.
- **Unavailable** when a required response cannot be obtained as above.

Only approved and converged permit the dependent handoff, subject to user approval. Otherwise report what is missing and pause dependent work. Report rounds, individual statuses, fixes, minor calls, rejected findings with reasons and final outcome. Keep technical escalation within the same limits and honour explicit single-reviewer instructions.
