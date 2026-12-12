---
name: council
description: Use when the user asks for a council review, asks what multiple models or providers think, or a review workflow escalates an unresolved technical disagreement.
---

# Council

Fan out a review or feedback request to three providers in parallel, verify what comes back against the real files, and synthesise one report.

## Roster and dispatch

1. Default roster: **Claude Fable 5.2**, **GPT 6.3 Astra**, and **Gemini 4 Neon**, each at high reasoning effort. If the user names different members, use those.
2. Resolve the models from the active catalogue and dispatch one fresh, read-only subagent per model in parallel, giving every delegate the same scope and prompt. If fewer than the requested providers are exposed, or a named member is unavailable, report that instead of silently dropping or substituting.
3. Verify each result against the actual files as it returns. Never edit files while another delegate is still reading the same checkout. If the user marks a delegate as non-blocking, treat a late result as feedback without holding synthesis or recording its score.

## Synthesis

Keep each required member's status alongside the synthesis. Use resolved names in reports. A verified blocker stands despite other approvals or high scores. Once all blocking delegates finish, combine their responses into one structured synthesis:

- **Consensus findings:** issues flagged by multiple delegates and verified against the files.
- **Verified solo catches:** real defects caught by one delegate.
- **Disagreements and rejected nits:** where delegates conflict or push scope creep. Fight scope creep; never invent work or chase a score once real defects are settled.

For standalone or ad hoc calls, include the request for a score out of 10 in each assignment and include a scorecard table (`no score` if omitted; never invent one):

```markdown
## Council review

Rounds: 1

| Delegate | Round 1 |
| --- | --- |
| <resolved name> | <score or no score> |
```

Only add or update a `## Council review` section in a PR description when the user explicitly asks to create or update the PR; never mutate a PR unasked, and never post a PR comment for the scorecard.

## Authority and calling workflows

- **Standalone invocation** (the user asks what the council or usual gang thinks): report the synthesis and stop. Do not edit files, start another round, or touch VCS/PR state unless the user asks.
- **Workflow invocation** (`requesting-document-review`, `requesting-code-review`, `finishing-development`): omit score requests unless the required format includes them. Pass the calling workflow's prompt template and boundary unchanged to every delegate, then return the synthesised findings to that workflow. The calling workflow owns triage (`receiving-code-review`), fix rounds, round caps, convergence, rulings, and VCS/PR rules.
