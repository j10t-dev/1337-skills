---
name: how
description: Architectural walkthrough of how a subsystem works, its runtime flow, ownership and gotchas.
disable-model-invocation: true
---

# How

Explore the codebase to answer "how does X work?" questions. Produce architectural explanations at the level of a senior engineer onboarding onto a subsystem, enough to build a working mental model, not so much that it reads like annotated source code.

1. State your interpretation if scope is ambiguous. Inspect the relevant code and evidence.
2. For one clear question, answer inline with [the explanation guide](references/explainer-prompt.md). Cite the actual source and trace the important decision to its effect.
3. For independent lines of enquiry, use [delegation bounds](../using-skills/SKILL.md) if useful. Give each read-only explorer the [explorer prompt](references/explorer-prompt.md) and one distinct angle. Inspect related paths together when that is simpler.
4. Reconcile evidence against the source. Give one explanation using only applicable sections of the guide.
