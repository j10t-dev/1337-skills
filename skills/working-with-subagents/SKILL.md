---
name: working-with-subagents
description: Use when delegating to a subagent, selecting a child model, composing a child assignment, or collecting delegated results
---
# Working with subagents

Delegate independent work when it saves time or adds useful coverage. Keep shared-copy implementers serial; run independent research in parallel.

1. Use models and roles exposed by the harness. Prefer the smallest reliable option; a matching role needs no override.
   - Use the active catalogue and supported reasoning settings.
   - Set model and reasoning effort together on every dispatch; a model override alone can reset effort to that model's default.
   - If only a known inherited model is exposed, use inheritance. Astra should only use low thinking.
   - Claude harness should use opus for planning and review, sonnet for implementation.
   - Pi and Codex should use astra for planning and review and gpt5.6 sol/luna as appropriate.
2. Use smaller models for lookups and mechanical edits, standard models for implementation, debugging and review, and the strongest for design and high-risk review. Briefly state why.
3. Allow only required tools; enforce writable paths where supported.
4. Assign scope, writable paths, exclusions, required context and checks. For code implementation and review, supply applicable principle skill paths and the decisions they bear on. Further delegation requires controller permission. Start children with a clean context, not a copy of the controller's transcript, where the harness offers the choice.
5. Use the child's results and the required review verdicts before accepting the task.
6. Use bounded, event-driven waits supported by the harness and continue independent work while a child runs. If a result is missing or truncated, request the report. Check live child state when completion is unclear; reconcile it with the report before redispatching work or accepting completion.
