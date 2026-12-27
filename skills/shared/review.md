# Choosing a review

Decide what could change for the user. Apply the rules in force when the run began, even if the work edits those rules. Reassess the actual scope at each handoff.

| Boundary | Required check |
|---|---|
| Mechanical change with unchanged meaning, such as spelling | Inspect the result and run applicable checks. |
| Finished change affecting behaviour, including prompts, policy and executable configuration | One fresh read-only reviewer over the complete change. Use this route for mixed or uncertain effects. |
| Written full-path design | Self-check, then one fresh read-only reviewer before the written design goes to the user and planning starts. The user can waive this, and the waiver covers later revisions of that design. A revision that changes what gets built or planned needs review again; a wording-only edit does not. |
| Outline, plan or unfinished task | Self-check. Request independent input only when the user asks or a specific uncertainty could invalidate dependent work. Name the decision and which work depends on it. |
| Explicit review request | Cover the requested boundary. A requested council replaces the single reviewer there. |

A document proposing work is intermediate, so its review never replaces the review of the finished change. An edit that changes instructions people or agents follow is a behaviour change. Design approval and permission for consequential actions remain separate.

For costly failures such as data loss, access grants, migration, destructive actions or recovery, give the reviewer the specific harm, a focused check and its observed result. For example, verify a denied request leaves the resource unchanged. Risk alone does not require a council.

## Evidence and escalation

- Verify the finished change first. Include outstanding edits, applicable requirements, evidence and gaps. Reuse a verdict only where content, scope, requirements and relevant environment still match. A task verdict alone cannot cover an unexamined feature.
- Get an independent judgement in a fresh context under [using-skills](../using-skills/SKILL.md). A missing, truncated or invalid verdict leaves review incomplete. Reconcile worker state, diagnose and retry only the missing response once on identical inputs. Keep valid responses. Report unavailable providers or evidence and pause affected work. Never silently substitute or count self-review as independent.
- Verify each finding against the requirements and actual work under [receiving-code-review](../receiving-code-review/SKILL.md). One real blocker survives any number of approvals. Recheck fixes, affected behaviour and introduced risks. A broader change reopens the corresponding scope.
- After checking evidence, take a still-disputed technical claim to [council](../council/SKILL.md) with the evidence and requirements. Honour an explicit single-reviewer limit. Put unresolved issues and consequential choices to the user. Never escalate recursively.
- The caller owns verdicts, round limits and completion. Only an explicit user waiver or the accepted no-tool route in [finishing-development](../finishing-development/SKILL.md) can replace required final implementation review. Neither grants VCS or delivery authority.
