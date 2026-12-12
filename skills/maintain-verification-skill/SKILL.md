---
name: maintain-verification-skill
description: "Use when the completion gate selects affected project verification journeys, or for /maintain-verification-skill and requests to audit a verification skill or feature map."
---

# Maintain a verification skill

A feature map rots the moment the app changes. Maintain any project-local verification skill with a feature map. The unit of rigour is the feature, not every sentence: cover every selected feature file from source and prove every selected feature live, without terminalising every bullet.

## Scope

An explicit audit defaults to the target skill's whole feature map. A [completion pass](../shared/verification-maintenance.md) receives the target skill, change boundary, selected journeys, new or removed behaviour, and reusable evidence. In the steps below, "every feature" and "each feature file" mean this selected scope. Keep unaffected entries intact and report the scope alongside the outcome; a scoped clean result is not a whole-application audit.

Expand selection when shared launch instructions, prerequisites or harness changes affect other journeys. Reuse source-reader findings and live evidence only when they meet the pass's requirements for the current code, instructions and environment, under [the shared verification policy](../shared/verification.md). Corrected instructions require a drive through those instructions.

## Outcomes

Pick one, and say which:

- **clean** — every selected feature got source and live coverage; nothing worth shipping. No branch, no PR.
- **changed** — proven doc, harness, or map corrections are left as uncommitted edits for the user to commit.
- **blocked** — coverage could not finish or a proven fix could not ship safely. Say exactly what blocked it.

## Edit scope

Only edit the verification skill's own directory (its SKILL.md, features/, and any harness scripts it owns). Never edit product code during a run: a behaviour the map describes that the app no longer does is either doc drift (fix the map) or a product regression (report it, don't paper over it in docs).

## Pass

0. **Locate the target.** Use the supplied target, or find the verification skill to maintain: the project-local skill whose body has launch/drive sections and a feature map (usually `<repo>/.agents/skills/verify-*/`). Several candidates → ask which one; none → report where you looked and the coverage gap, then stop without creating a skill.

1. **Index hygiene.** Read the feature map README and glob its sibling files. Fix missing, extra, duplicate, or dead entries within the selected scope; in a completion pass, add journeys for new behaviour and update or remove entries for intentionally removed behaviour. Lightweight; no generated inventory.

2. **Source inspection.** For selected features missing current evidence, inspect related sources inline. Where useful, split independent read-only enquiries under [using-skills](../using-skills/SKILL.md). For each feature record its behaviour, source entry points, cited drift or none and one live recipe. Only the controller edits and drives.

3. **Reconcile.** Each selected feature needs current source evidence. Merge overlapping recipes into as few app states as practical. Spot-check cited drift; don't re-prove clean claims. Sweep the selected change boundary, or recent churn in a full audit, for user-facing surfaces missing from the map — require a concrete source path before calling one missing.

4. **Live pass.** Live proof is required even when source looks clean. Reuse applicable live evidence and drive each selected feature whose proof is missing or invalidated. The coordinator owns all driving, following the verification skill's own Launch model: one long-lived instance driven serially for servers and UIs, or a fresh isolated session per drive for short-lived CLIs.
   - **Three invariants throughout:**
     1. *Health check before driving:* never drive an instance you have not health-checked since it last did something surprising (run doctor before the first drive, on each fresh session when sessions are the unit, and after any failed drive). Where doctor cannot detect the failure (such as a wedged UI state on a healthy process), reset to a known state or relaunch rather than hoping.
     2. *Evidence survives cleanup:* confirm captured evidence remains at its named location after every cleanup rather than assuming it survived.
     3. *Clean every drive's residue:* nothing a drive started outlives its usefulness; clean failed-iteration residue whether the session is stuck, exited, or shared (on a shared instance, clean the residue, not the instance).
   - **Doctor drift:** if doctor fails because of skill drift, fix it within edit scope and retry once, restarting only what the fix invalidated, before calling the pass `blocked`.
   - **Unreachable features:** record `blocked` with the attempted route and missing prerequisite. Correct missing instructions as drift. Name separately what live evidence actually proved.
   - **Re-proof and teardown:** re-drive any harness fix live before shipping, and run final teardown after the last drive (including re-proofs) so nothing outlives the run while evidence stays intact.

5. **Triage.** Wrong or missing user-POV description → doc drift, fix it. Working behaviour the harness can't drive → harness gap, fix it; make helper scripts executable and document their invocation in the skill body. App behaviour that's actually broken → product gap; record it for the user, keep it out of the proposed change.

6. **Propose or stop.** In a completion pass, return the outcome, selected coverage, evidence and any edits to the controller for final review, using the development task's existing VCS authority. Standalone, leave proven corrections uncommitted, re-read every changed file and await commit instruction. For clean or blocked, report the outcome and coverage honestly; do not open a PR.

Keep concise run notes (features covered, unreachable prerequisites, confirmed drift, outcome) in a scratch location; don't commit them.
