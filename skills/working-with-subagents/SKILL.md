---
name: working-with-subagents
description: Use when delegating to a subagent, selecting a child model, composing a child assignment, or collecting delegated results
---
# Working with subagents

Delegate independent work when it saves time or adds useful coverage. Keep shared-copy implementers serial; run independent research in parallel.

1. Use models and roles exposed by the harness. Prefer the smallest reliable option; a matching role needs no override.
   - Inspect the active model catalogue and supported reasoning settings before choosing overrides.
   - Set model and reasoning effort together on every dispatch; a model override alone can reset effort to that model's default.
   - If only a known inherited model is exposed, use inheritance.
2. Match model tier to task risk: smaller models for lookups and mechanical edits, standard models for scoped implementation, debugging, and routine task review, and strongest-tier models for design, architecture, planning, and high-risk or final review. Briefly state why when overriding.
3. Allow only required tools; enforce writable paths where supported.
4. Assign scope, writable paths, exclusions, required context and checks. For code implementation and review, supply applicable principle skill paths and the decisions they bear on. Further delegation requires controller permission. Start children with a clean context, not a copy of the controller's transcript, where the harness offers the choice.
5. Use the child's results and the required review verdicts before accepting the task.
6. Use bounded, event-driven waits supported by the harness and continue independent work while a child runs. If a result is missing or truncated, request the report. Check live child state when completion is unclear; reconcile it with the report before redispatching work or accepting completion.
