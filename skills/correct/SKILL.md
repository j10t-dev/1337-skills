---
name: correct
description: "Eliminate repeated agent mistakes in a repo at the highest enforceable level (architecture, types, lint, tests, then docs)."
disable-model-invocation: true
---

# Correct

The operator keeps correcting agents in this repo for the same mistakes. Diagnose repeated failures first. Show evidence and proportionate remedies. Apply only authorised changes.

Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.

## Find the mistake classes

First, read recent commits, reverts, review comments, agent instruction files, and comments that explain workarounds. Group the mistakes into classes. A class counts once it has happened twice.

## Fix each class at the highest level that works

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint rule or check script whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more.
3. **Test the behaviour.** Fix or delete any test that still passes when the behaviour it checks breaks, or that fails when only the internals change.
4. **Write docs or agent rules last, only for judgement calls.** Nothing fails when an agent skips them.

## Fix and prove

Present each remedy separately. Obtain authority for broader remediation, deletion or changes to project instructions. Commit only on instruction. Prove each new check fails on a real past mistake. Exceptions go on the offending line with a reason, an expiry date, and a human's approval.

Lint enforcement applies to the repository you are correcting; a skills pack carries no checkers.

## Keep the rule table

When authorised, keep a table in the project's AGENTS.md that pairs each rule with what enforces it. When a correction recurs, check the rule and its enforcement. If the rule was already there and nothing enforces it, that's a repeat, so fix it at the highest level in the same change. Drop a rule once its mistake can't happen.

**Reply:** each class with its evidence, the level you picked, and why a higher level didn't work.
