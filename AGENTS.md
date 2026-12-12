# Working in 1337-skills

- Before maintaining skills, check [Evaluating](evaluating/README.md). Routine audits, rewrites, refactors and upstream syncs cover core skills only. Skip each listed skill's whole directory, including bundled files. Check discovery, links, licences and safety across the pack. Report problems in trial skills and leave them unchanged unless the user explicitly requests work on them.
- Add new trial skills and third-party imports to Evaluating by default. Preserve upstream content, licence and intended invocation. Record the source, revision and any necessary local changes. Promote a skill to core only on request. Evaluation status never changes how a skill is selected or invoked.
- Core skills, shared guidance and hooks must work with every trial directory absent. Do not name, link to, invoke or assume output from a trial in core, even as an optional step. Trials may use core. Before changing either catalogue, check the resulting core for references in prose, prompts and scripts.
- Read the README section "Intentional Divergences from Upstream" before syncing anything from obra/superpowers. Update it when you add a delta.
- Load `skills/writing-for-agents/SKILL.md` before editing any skill.
- Write canonical prose in UK English without naming a harness.
- When `skills/drawing-diagrams` changes, run `bun test` in `skills/drawing-diagrams/scripts`. When `skills/statechart` changes, run `bun run test` in `skills/statechart/scripts`. Do not add test scripts for skill prose.
- Four tree rules hold; check them by reading, or with a throwaway script you do not commit:
  - Each `SKILL.md` is under 20,000 bytes.
  - `skills/` holds no `CREATION-LOG.md`, `test-*.md` or stray `*.test.ts` files.
  - No `SKILL.md` body contains a dollar sign followed by a digit.
  - Skills invoke bundled scripts by interpreter and `<skill dir>/` path, as in `bash <skill dir>/scripts/render`.
- These rules exist because skill loaders re-attach bounded skill prefixes after compaction and some substitute dollar-digit arguments into skill bodies.
- VCS is jj. Never run git. Commit only on explicit instruction.
