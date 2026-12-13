---
name: writing-for-agents
description: Use when writing, editing or auditing skills and project instructions such as AGENTS.md or CLAUDE.md.
---

# Writing for agents

Decide what the reader must do differently. For an audit, inspect the document as evidence and report the findings. Reading a workflow for review neither activates it nor authorises editing it.

1. Name the request that should trigger the instructions and a nearby request that should take a different path. For skills, choose [invocation and packaging](SKILL-MECHANICS.md) first.
2. Put the first action, permission boundary and condition for stopping near the top. Write each decision once, beside its exceptions.
3. Keep common steps here. At each branch, link the extra material by the decision that needs it. For competing triggers, long references or repeated rules, see [editing examples and rationale](references/editing.md).
4. Trace both requests from the entry point. Open the links they need, verify examples against their stated inputs and follow each handoff. Check what the next reader receives, what they may change and when they must stop.

## Worked rewrite

Weak wording reads “Check the results and ask if necessary.”

A more precise version reads “Compare the saved screenshot with the requested viewport. If the file is missing, report which viewport is unverified and pause its approval. Otherwise record the dimensions and any visible differences.”

Finish when each request reaches the intended action, the examples agree with the rules and the reader can identify the evidence required to continue or stop.
