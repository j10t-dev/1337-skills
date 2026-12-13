# Editing instructions

## Work through a branch

“Use the review process when appropriate” leaves both the trigger and the handoff open. Try “For a behaviour change, give the reviewer the complete change, requirements and check results. Wait for a verdict before delivery.” Then trace a spelling correction and a changed default. A spelling correction should reach inspection. The changed default needs the review handoff. Keep the actual policy in [review selection](../../shared/review.md).

## Choose the trigger

A description is often the only part a reader sees before deciding whether to load the file. Give each genuinely different request one trigger. Test it against a near miss.

| Weak trigger | More useful trigger | Near miss |
|---|---|---|
| Use for TypeScript | Use for TypeScript implementation, API design or review | Looking up a symbol |
| Review documents | Use when a design or plan needs an independent verdict | Reading a plan to implement it |

Put universal rules beside the action they govern. Link occasional branches where they become relevant. For example, “On interruption, follow [recovery](../../subagent-driven-development/recovery.md) before resuming the task” is more useful than a list of related documents at the bottom.

## Choose the leading words

Start a trigger with the task the reader will recognise. A familiar term such as “regression” or “baseline” can recall a whole procedure. Reuse the same term for the same decision across the trigger, steps and examples. Define specialised terms at first use. Prefer a short literal description when a coined label would add a lookup.

Negation still calls attention to the action being discouraged. “Do not guess” gives the reader no replacement action. “Check the installed version and read its help” tells the reader where to get evidence. Retain explicit prohibitions for hard boundaries and pair them with the safe action. “Never delete an earlier decision. Link the new decision to it.”

## Decide what to split

An always-loaded description costs attention on every request. A manual command costs the user effort to remember. Select [invocation mode](../SKILL-MECHANICS.md) according to who must recognise the need.

- Keep an ordered procedure short enough that its current decision stays visible. Name the evidence that ends each step.
- Move reference material used by one branch behind a link. Keep exceptions beside the rule when every reader needs them.
- Split a workflow across agents only when independent context matters. Moving the next step into another file still leaves it visible to the same reader once loaded.
- Keep a shared rule in one file. Link from each caller and say when to follow it. Read configuration and command help directly for changeable defaults.

### Information hierarchy and co-location

Order information by when the reader needs it. Keep actions in execution order. Put definitions used throughout the procedure near the first step that needs them. Put unusual branches in linked references. A short list of equally important rules can stay together in the main file.

Keep the definition, exceptions and stopping condition for one decision together. A separate exceptions section makes the reader combine distant rules and may let them finish too early. Move a whole decision behind a link when it is rare. Keep the condition for following that link in the main path.

### Prevent premature completion

Visible later steps can draw attention away from unfinished checks. Test the completion criterion on two dimensions.

- **Clarity.** Can the next reader tell whether the step is finished? “The tests ran” leaves the result open. “Record the exit status and list every failing test” is observable.
- **Demand.** Would satisfying the condition actually prove enough? One passing route cannot establish that every changed route works. Name the complete set and what counts as evidence for each member.

Sharpen the criterion before splitting a procedure. If readers still skip an essential check, consider a real handoff after the evidence is available. A file boundary alone cannot enforce the sequence.

## Replace vague instructions

“Check everything thoroughly” gives no stopping condition. “Match every changed route to a test result or list the unverified routes” names both the scope and the missing-evidence path.

“Handle errors appropriately” hides a decision. “If the file cannot be read, report the path and operating-system error. Continue with independent files” gives the next action and the boundary.

## Prune stale or ineffective rules

Read each sentence against the current workflow. Remove guidance for paths that no longer exist. Repeated additions can bury the live decision under old workarounds. Preserve the reason for a deliberate divergence in the sync record, where a future maintainer needs it.

Use a no-op test for a suspected redundant instruction. Give equivalent fresh readers the same ordinary request and edge case with and without the sentence. Compare first actions, checks and stopping points. If the sentence makes no observable difference, consider removing it. Check which model and context were used before generalising. Retain explicit permission boundaries even when ordinary examples pass.

## Test the handoff

Trace an ordinary case, a blocked case and a recovery. For each, start with only the information the next reader will have. Can they find the applicable rule, act within permission, verify the result and stop at the right point? If a necessary link is missed, sharpen its trigger before copying more text into the main skill.

Recompute numbers and compare examples with the actual interface. Check that linked headings still exist and relative paths still resolve after moving material. Remove repeated instructions and claims that no longer affect a decision.
