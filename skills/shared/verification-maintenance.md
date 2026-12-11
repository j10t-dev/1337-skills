# Verification maintenance at completion

Before final code review of a completed feature or ad-hoc change, check whether the change invalidates project verification. This gate runs once for the completed scope, including uncommitted work. Task acceptance and intermediate task reviews do not each start a maintenance pass. Reuse a recorded assessment and proof when they still cover the final code, verification files and environment; revisit only what later fixes invalidate, following [verification.md](verification.md).

## Assess applicability

Identify the complete change boundary and existing evidence. Find application verification skills through project instructions, `.agents/skills/` and any other documented locations. Read their feature maps to establish coverage. If no application verification skill exists, report where you looked and the coverage gap. Keep the project's required checks and skip maintenance. The gap alone does not authorise generating a new skill.

When an application verification skill exists, dispatch one read-only assessment agent under `working-with-subagents`. Supply the change boundary, the project skill paths, changed source and configuration, and available verification evidence. The agent checks:

- Which mapped user journeys, launch instructions, prerequisites, selectors or harness commands the change affects, including new or removed user-facing behaviour missing from the map.
- Whether relevant existing evidence covers the changed behaviour and current verification instructions, and where coverage or evidence is missing.

The agent returns each selected project skill and journey, the changed source or configuration that justifies selection, evidence that can be reused, and gaps or blockers. An unaffected result names the inspected boundary and why coverage still applies. The agent neither edits files nor drives the application. If delegation is unavailable, the controller performs the same assessment and records that it was inline.

## Maintain the affected scope

For each affected application skill, invoke `maintain-verification-skill` with its absolute path, the selected journeys, new or removed behaviour, the change boundary and reusable evidence. Limit completion passes to affected journeys. An explicit full audit still covers the whole map.

The controller owns maintenance and live driving. Reuse assessment/source-reader findings when they supply the evidence the maintainer requires. Add missing journeys to an existing map when source establishes the intended behaviour. Expand coverage when shared launch code, harnesses or prerequisites affect other journeys.

Prove corrected instructions by following them. Reuse applicable live results under the shared verification policy. Recheck evidence affected by a changed recipe or dependency.

Maintenance edits verification artefacts only. Report product bugs to the controller for handling within the development task's authority. Preserve the required behaviour when investigating failures. Missing required coverage, unreachable prerequisites and blocked verification are explicit gaps, handled under the shared failure policy before affected completion claims. Keep unrelated authorised work moving.

## Hand off to final review

Record the assessed change boundary, selected scope or reason no maintenance applies, maintenance outcomes, evidence paths and remaining gaps in the existing progress record or task report. No separate ledger is required. Include all maintenance edits and this result in the final code review. If review fixes invalidate it, maintain the affected portion and include those edits in the next review.

For a maintenance-only task, its completed scope and proof supply the gate result; do not invoke maintenance recursively. Maintenance grants no additional commit, external-action or production-access authority.
