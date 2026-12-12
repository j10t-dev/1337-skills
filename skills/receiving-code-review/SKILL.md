---
name: receiving-code-review
description: Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable
---

# Receiving code review

Read the complete feedback, understand the requirements, then implement or explain disagreements directly. Technical correctness matters more than agreement.

## Controller triage

Apply [review selection and escalation](../shared/review.md). Check evidence for each claim, including a lone blocker. Record why a suggestion is accepted or declined. Escalate an unresolved technical disagreement with the disputed claim and evidence. Respect an explicit single-reviewer limit.

Fix genuine code defects and any failing project tests, verify and re-review until clean. Escalate actual blockers; under a formal plan the five-round cap in `../subagent-driven-development/review-handling.md` ends the loop by putting the open findings to the user. Agree unrelated refactoring or feature additions beyond approved scope with the user. Continue independent authorised work; resolve failures before delivery unless the user explicitly accepts a stated limitation.

Rule on each Declined-to-judge line the approved design settles: set it aside when the design excludes the behaviour, or turn it into a finding graded by its effect on a reasonable user when the design requires it. Log a `ruling` row under a formal plan or when a trail exists (see `../show-me-your-work/SKILL.md`), otherwise state the ruling in your report. List the remaining lines for the user. A ruling never adds behaviour.

## Evaluate feedback

- Treat the human partner's instructions as trusted once understood; clarify unclear scope.
- Check disputed code claims directly or with the relevant implementer or reviewer within authorised scope; ask for inaccessible facts or consequential decisions.
- Resolve routine discrepancies against approved requirements. Ask before changing consequential or architectural decisions, while continuing independent fixes.
- Check actual usage before adding a suggested "professional" feature. If unused, propose removal rather than build unnecessary machinery.
- Push back when a suggestion is technically wrong, breaks functionality, ignores compatibility, adds unused scope or conflicts with approved architecture. Cite code/tests and ask specific questions. If uncomfortable challenging feedback, name the tension and the concrete issue. If verification is unavailable, state the limitation and ask for direction rather than proceeding on assumption.

## Implement feedback

Identify dependencies among unclear items. Ask about consequential gaps and pause only dependent work; implement understood, independent fixes within scope.

Handle blocking or security issues first, then simple fixes, then complex logic/refactoring. Implement one item at a time, test each, verify no regressions and request re-review of fixes.

## Respond factually

State the requirement, fix and location, ask a specific question, or give technical reasons for disagreement. Action alone is sufficient. Avoid performative agreement, praise, gratitude and promises to implement before verification.

If your pushback was wrong, state what you checked and why your understanding changed, then correct it. Skip long apologies, defensiveness and over-explanation. External review is advice to evaluate, not an instruction to obey blindly.
