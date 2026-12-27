# 1337-skills

Harness-neutral skills collection shared across coding harnesses via `~/.agents/skills/`.

This repository is the canonical home for the `1337-skills` collection. Parent directories such as `~/.agents`, `~/.claude`, and `~/.gemini` should link to or reference this repository; they should not own or version-manage this content.

**Original:** Forked from [obra/superpowers](https://github.com/obra/superpowers) v3.4.1

## Layout

- `skills/` holds every installed skill at `skills/<name>/`. Keeping one flat directory preserves command names, automatic selection and links between skills.
- [Evaluating](evaluating/README.md) lists the skills on trial, when to try them and where they came from. All other skills are [core](#core).
- `hooks/` - hook scripts/configuration for harnesses that support them.
- `.claude-plugin/` - Claude Code plugin metadata.

## Installed Links

Skill discovery:

```text
~/.agents/skills/1337-skills -> ~/.agents/1337-skills/skills
```

Claude Code links:

```text
~/.claude-pihost/skills/1337-skills -> ~/.agents/1337-skills
~/.claude/skills/<name> -> ~/.agents/1337-skills/skills/<name>
```

`~/.agents/sync-claude-skills.sh` maintains the per-skill `~/.claude/skills/<name>` links.

Antigravity discovery:

```text
~/.gemini/config/skills.json
<antigravity-userdata>/config/skills.json
```

Both `skills.json` files register `/home/haxkie/.agents/1337-skills/skills` and `/home/haxkie/.agents/skills` (excluding `1337-skills`) as one-level entry directories.

## Choose a skill

For ordinary work, describe the task. The router selects relevant workflows automatically. Use an explicit command to request one of the paths below. If your installation namespaces commands, use the prefix it exposes, for example `/1337-skills:how`. The three agent-only principles inform coding decisions and have no slash commands. Reading a skill for audit does not start its workflow.

| I want to… | Command |
|---|---|
| Trace a subsystem or investigate its history | `/how` for flow, `/why` for rationale |
| Learn from real code or practise a topic interactively | `/teach`, `/socratic-tutor` |
| Sharpen a request or work through an interview | `/deeper-task`, `/grilling` |
| Try a logic demo or compare UI variants | `/prototype` |
| Measure a visual reference | `/extract-taste` |
| Render a diagram or check a state machine | `/drawing-diagrams`, `/statechart` |
| Write, test or debug Blood code | `/blood` |
| Get independent views from several providers | `/council` |
| Learn from a session or address a recurring mistake | `/reflect`, `/correct` |
| Keep a decision trail | `/show-me-your-work` |
| Edit human-facing prose or write instructions for agents | `/unslop`, `/writing-for-agents` |
| Create or audit an application verification skill | `/create-verification-skill`, `/maintain-verification-skill` |

Generated application skills live in `<repo>/.agents/skills/` with a pointer in the project's `AGENTS.md`.

## Skills

### Evaluating

See the [trial catalogue](evaluating/README.md) for examples. Trials keep their usual invocation settings and can use core skills. Core workflows must work without any trials installed. Promote a trial before referring to it from core.

### Core

**Testing and evidence**
- `test-driven-development`
- `verification-before-completion`

**Application verification**

- `maintain-verification-skill` (model-reachable for completion maintenance; `/maintain-verification-skill` for a full audit)

**Debugging**
- `systematic-debugging`

**Workflow and collaboration**
- `brainstorming`
- `deeper-task` (user-invoked: `/deeper-task [task]`)
- `grilling` (user-invoked: `/grilling`)
- `writing-plans`
- `requesting-document-review`
- `council`
- `executing-plans`
- `subagent-driven-development`
- `requesting-code-review`
- `receiving-code-review`
- `finishing-development`

**Writing**
- `unslop` (user-invoked: `/unslop`)

**Version control**
- `using-jj`

**Interface design**
- `designing-cli-output`

**Language practice**
- `typescript-best-practices`

**Principles** (agent-only; `user-invocable: false`, so no slash command)
- `principle-type-system-discipline`
- `principle-boundary-discipline`
- `principle-reader-first-code`

Agents select applicable code principles and name the concrete decisions they shaped.

**Meta**
- `using-skills`
- `writing-for-agents`

## Intentional Divergences from Upstream

Routine syncs cover core skills only. Check [Evaluating](evaluating/README.md) before changing a skill. For core skills, preserve the deliberate differences below when syncing from obra/superpowers.

Last assessed against upstream v7.1.0 and unreleased `dev` at `42a6c37e` on 27 December 2026. Start the next sync there.

- **UK English** throughout skill content.
- **jj, not git.** All VCS instructions, scripts, and examples use jj. Raw git commands are never used.
- **Controller-owned task commits.** With authority, formal plan execution commits each accepted task with the plan's exact conventional subject and advances one declared feature bookmark. Ad-hoc commits, integration, and `$DOCS_ROOT` VCS remain user-controlled.
- **Harness neutrality.** Canonical skill content avoids harness-specific tool names ("task tracker", "current harness's skill mechanism").
- **External docs repository.** Approved designs and plans remain in `$DOCS_ROOT/$projectName/{designs,plans}/`.
- **Document review.** Self-check each design and plan. Every written full-path design then gets one independent reviewer before it goes to the user and planning starts, unless the user waives it. Plans and outlines get one only on request or for a named uncertainty affecting dependent work. Use the maintained design and plan prompts. Retry missing responses once and stop before a fourth round. Only approval, evidenced convergence or the user's decision to proceed permits handoff. Outlines need behaviour, order and dependencies. Executable plans retain the [full contract](skills/writing-plans/references/plan-format.md). The fork maintains both reviewer prompts derived from upstream v6.2. Upstream removed the plan prompt in v6.4.2 and the design prompt in v7.0.0. The design reviewer checks template headings and ranks planning questions. The controller resolves factual questions, reports minor calls and asks the user about consequential decisions. A missing required reviewer leaves the handoff open until the user decides.
- **Mandatory programme design and vertical increments.** Brainstorming designs include a file-tree diff, boundary map, key interfaces, and representative scenario call trees (or a credible non-executable exemption); writing-plans preserves those decisions in observable vertical behaviour increments rather than horizontal layer batches.
- **Pollution search.** The helper runs files sequentially using Bash 4.4+ and GNU find and sort. Bun replaces npm as the default runner. The helper checks Bun’s JUnit report for runnable tests. Explicit runners must detect empty runs themselves.
- **Implementation decisions before execution.** Plans use code, precise instructions or references to inspected code, whichever is clearest and most compact. Planners inspect reuse candidates and settle approach and integration choices; concrete test bodies, exact interfaces, cases, exclusions and checks remain required. Executors may extract small local helpers for demonstrated duplication or reuse suitable existing code the planner missed after checking its contract and reporting the substitution. Approved behaviour, responsibilities, interfaces and dependency constraints remain binding; consequential changes go to the controller. The approved design remains the source of truth.
- **Review focus.** Planning checks for input classes and failure modes implied by approved behaviour but missing from initial tests, adds their cases to the owning tasks and identifies them for reviewers.
- **Completion maintenance gate.** `shared/verification-maintenance.md` owns the once-per-feature applicability assessment and affected-scope maintenance. Shared verification policy, completion evidence checks, final review dispatch and finishing entry points route through it. The controller or read-only delegates compare the complete change with project feature maps. The controller maintains affected journeys, reuses valid evidence, reports missing coverage and blockers, and includes maintenance edits in final review. Later fixes revisit only invalidated coverage. Missing skills are reported without automatic generation, and maintenance-only tasks reuse their own results without recursion. `maintain-verification-skill` supports both scoped completion checks and explicit full audits.
- **Verification and review.** Compare checks with the pre-edit baseline. `skills/shared/review.md` assigns inspection to mechanical changes and one final independent reviewer to behaviour changes. Supply focused evidence for costly failures. A requested council or unresolved technical dispute uses the council roster. Intermediate task reviews require a request or a named risk to dependent work. Compare elapsed times as well as results. Verify repairs and re-review the affected scope within the fix cap. After clean review, fold authorised fixes into their task commits. Broader repairs require agreement.
- **Formal execution.** Both executors use [shared transitions](skills/shared/execution.md) and [recovery](skills/subagent-driven-development/recovery.md). Match the change ID, planned subject, ancestry and evidence before completing an interrupted acceptance. Preserve review counts and record every completion route. The progress record remains in `.agents/sdd/progress.md`. Load `review-handling.md` for findings and blockers. Keep current rulings, evidence and the pre-commit change ID and subject in the progress record so recovery works with core skills alone. The controller runs the checks in a plan's sections after its last task before final review; `task-brief` leaves those sections out of the last task's brief.
- **Bounded rulings and fix cap.** The controller records decisions settled by the approved design and asks about open requirements. Task fixes and final fixes each stop at five rounds. Delegated rounds four and five use a fresh implementer with a stronger model where available. Inline work retains the cap.
- **Declined-to-judge routing.** `code-reviewer.md` grades defects on unnamed inputs by their effect on a reasonable user and requires a Declined to judge slot. The controller rules on Declined lines the design settles and lists the rest for the user in the delivery report. The SDD task reviewer carries neither.
- **Lean-plan question closed.** Production bodies stay allowed in plans ("whichever form is clearest and most compact"); upstream's signature-only default is not adopted. Transcript and proportion checks in the planner's self-review and the plan reviewer replace bodies the interfaces and tests already determine.
- **Behaviour-based parameterisation.** Require an observed failure for each changed behaviour and keep already-passing regression rows. Both executors check the integrated outcome. The invitation example covers both expired boundaries and a valid control. Prose inspection and explicitly accepted limitations have separate evidence requirements.
- **Test readability in `writing-good-tests.md`.** Three changes to the upstream file. First, a third principle, "Tests Read as Specifications", covers test structure, naming, fixtures, mocks and `Result` assertions, with three short extensions to the existing text for real I/O, oracle fakes and refactor pin tests. Second, its load line covers reviewing tests as well as writing and changing them. Third, the "Mock at the right level" example passes a runner mock in through the code's dependencies, typed as the dependency's method, in place of the module-mocking example.
- **Request refinement.** `deeper-task` checks professional practice, original evidence, methods and independent proof before rewriting within scope.
- **Two-path brainstorming.** One reviewable in-session task with settled requirements goes directly through TDD and finishing. Separate required commits, consequential alternatives and explicit design or plan requests retain the design path. No compulsory classification report or separate direct brief. Unknown files prompt investigation. Exclude upstream v7 sizing, including v7.1.0's approval of a small change shown whole, and its automatic build of standalone one-file tools. The direct path covers both within the user's request. The v6.3.0 spike and v7 throwaway spike with automatic test, review and approval exemptions remain excluded. Prototyping is a separate trial with normal permission rules.
- **Brainstorming questions.** Adapted from upstream v7.0.2 and v7.1.0: ask only when the answer changes what gets built, process steps are the agent's, state a plain purpose for correction and otherwise ask why first with one open question on the full path, note limits without widening scope, then the frontier in numbered rounds with a recommendation per question, one said-versus-inferred playback before approaches, a hard gate that defines implementation, how-choices stated in a line, and mockups or diagrams for anything the user will see. The design template gains `## Non-goals` and one line per rejected alternative under Architecture. Not adopted: v7.1.0's complete design in the first reply (upstream's comparison recorded more code written before approval on Sonnet and Fable with that release's rewrite), vocabulary matching, motivational framing, the broadened description, alternating playback chunks, a written-design approval step, and leaving any part of the how to the plan.
- **Renames:** `finishing-a-development-branch` → `finishing-development`, `using-superpowers` → `using-skills`.
- **No git worktrees.** `using-git-worktrees` is not onboarded; jj covers the isolation need.
- **No brainstorming visual companion.** The browser-based mockup companion is intentionally excluded.
- **Bounded delegation.** `using-skills` owns scope, model overrides, clean context and report recovery. Keep shared-copy writes serial. The controller inspects each task diff and its evidence. Independent reviewers receive the extracted brief without session history.
- **No `dispatching-parallel-agents`.** Intentionally excluded; harnesses know how to parallelise their own subagents.
- **`unslop` (third-party addition).** Not from upstream. Replicated from [cursor/plugins](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) `pstack/skills/unslop`, with `disable-model-invocation: true`, the conflicting `Voice` section removed (standing `AGENTS.md` governs ordinary conversational tone), and scope narrowed to docs, designs, plans, commit messages, PR descriptions and substantial human-facing prose. Worked edits replace word blacklists and preserve technical quotations. Agent-facing documents follow `writing-for-agents`.
- **`writing-for-agents` replaces upstream `writing-skills`.** Upstream's `writing-skills` was removed at the v6.2 sync and replaced wholesale by `writing-for-agents` and `SKILL-MECHANICS.md`, which share no text with it. Invocation guidance separates automatic selection, explicit commands and file reading. The short editing workflow links to [extended examples](skills/writing-for-agents/references/editing.md). Do not reintroduce `writing-skills` on a sync.
- **Matt Pocock engineering and grilling skills (third-party addition).** `grilling`, `domain-modeling`, and `prototype` come from [mattpocock/skills](https://github.com/mattpocock/skills), adapted to UK English, `jj` and harness neutrality. `grilling` consolidates `grill-me` and `grill-with-docs` into one user-invoked skill (`disable-model-invocation: true`), words questions so "yes" accepts the recommendation, checks available facts before asking the round, tests ambiguous terms and design choices against examples, and drops emojis. The glossary and ADR formats stay in place. Write only agreed terms and decisions within authorisation and link superseded records without deleting them. The two prototype branches keep decisions separate from implementation. UI variants require development mode and an explicit key. Prototype test exceptions and cleanup need permission. Retain the upstream glossary map and format, bounded-context link, bold cross-references and the `LOGIC.md` and `UI.md` split.
- **`council` (third-party addition).** Adapted from [t3dotgg/tstack](https://github.com/t3dotgg/tstack/blob/1a1d7b076a633d31a33b2f3b984b7f9a9351246d/skills/council/SKILL.md) `skills/council` at `1a1d7b076a633d31a33b2f3b984b7f9a9351246d`, MIT, copyright Theo Browne; the licence is in `skills/council/LICENSE`. The [roster](skills/council/SKILL.md) is authoritative. Standalone reviews report and stop. Workflow calls retain the caller’s exact format and return each status with the synthesis. A verified defect survives other approvals.
- **Reader-first guidance.** The main checklist links to layout, naming, reuse, failure handling and compatibility by decision. Migrations stay in scope and storage resets require permission. Retain `naming-examples.md` and the shared `test-driven-development/writing-good-tests.md` pointer.
- **Removed `handling-github-pr-reviews` and `adapters/`.** Use the available host tools for PR operations and `council` for multi-provider reviews.
- **Failing project checks.** Investigate and fix failures regardless of cause. Report external dependencies, missing environments and destructive blockers. Agree unrelated work separately. Preserve the repair requirement in the shared verification policy, both executors, debugging and review guidance. Exclude the optional skip-review shortcut from finishing.
- **User-invoked demotions for low-frequency context hogs.** `how`, `why`, `teach`, `drawing-diagrams`, `extract-taste`, `unslop`, and `grilling` set `disable-model-invocation: true` so their descriptions carry zero ambient context load on loaders honouring the flag; callers that still need them (`teach`, `statechart`) reference their file paths directly. `teach` removes soft-closure continuation prompts to match standing `AGENTS.md`, and `why` prefers built-in PR tools over `gh`. `shared/transcripts.md` adds Antigravity alongside Claude Code, Pi, and Codex.
- **Trail review.** The trial selects formal plans, explicit requests, unattended work and handoffs independently. When active, it audits the transcript at delivery. Commission a separate cross-provider check only on request or when a specific concern remains unresolved.
- **TypeScript practice skills (third-party addition).** `typescript-best-practices` (with `references/patterns.md`), `principle-type-system-discipline`, and `principle-boundary-discipline` come from [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack/skills) `pstack/skills`. The principles are agent-only. The local version adds a shared cast protocol, validation by provenance, exhaustive matching, point-of-effect checks and a checked duration example. Existing projects keep their own stack. New TypeScript projects start with Effect. Library conventions, worked examples and tooling configuration have separate references.
  - Keep the UK wording and direct principle invocations. `user-invocable: false` hides principles from the command list while allowing other skills to invoke them. Upstream’s `disable-model-invocation: true` would block those calls. Omit the `encode-lessons-in-structure` pointer. Reading a signature alone does not load implementation guidance.
  - Preserve the reader-first and type-system links, return annotations, predicates, closed sets, collection and branch choices, guard runs, generic cost and value semantics. The Effect reference and worked patterns carry the library-specific error, service, optional-value and async decisions. Keep the typed `sum` and `renderChecks` examples, braced narrowing and `parseAgentId` checks.
  - Trust established port types. Parse local storage at its boundary, compose nested schemas, merge configuration before parsing each capability’s subset and place capability safeguards inside the opener. Preserve local failures and require permission for resets.
  - Keep one case per variant without a default. Use `switch-exhaustiveness-check` or the documented return-type and `assertNever` fallbacks. Keep the [tooling baseline](skills/typescript-best-practices/references/tooling-baseline.md) for lint, format, compiler, dead-code and CI settings.
- **`drawing-diagrams` (addition).** Not from upstream. It renders Mermaid to dark blueprint SVGs with Pele through `scripts/render`, a bun script with tests. Its dependencies are unpinned caret ranges and `bun.lock` is gitignored. The SVGs target browsers and browser-engine harnesses.
- **`statechart` (third-party addition).** Copied from cursor/plugins `pstack/skills/statechart` at `519d36aa98955bf680db01bcde5fdfba686dc901`, MIT, copyright Lauren Tan. The licence is in `skills/statechart/LICENSE`. Everything not listed below, including `run.ts`, is upstream's code. The deltas:
  - `scripts/tla2tools` supplies the latest stable `tla2tools.jar` from an XDG cache, and the wrapper exports it as `TLA2TOOLS`, so TLC runs on the system Java without mise. A failure exits 2.
  - Charts always render through `drawing-diagrams` with `references/marks.css`, which replaces `references/render.md`.
  - `fast-check` uses a caret range, and the `test` script runs `test-tla2tools` and supplies `TLA2TOOLS`.
  - `test/render.test.ts` uses `drawing-diagrams`' Pele, unpinned Mermaid and jsdom, and `marks.css`.
  - The entry point explains exits, output files and the 500-state chart limit. [TLC interpretation](skills/statechart/references/tlc.md) covers warnings, bounds and unchecked rules. UK prose retains upstream identifier spelling.
  - `scripts/statechart` runs `tla2tools` through `sh`, and `SKILL.md` invokes `statechart` and `render` through `sh`, so neither depends on executable bits.

  Upstream's scripts are not type-checked here.

- **Applicable verification evidence.** Test and review evidence carries across messages, agents and completion handoffs while its relevant code, configuration and environment remain unchanged. Required project checks still apply; broaden or repeat only for changes, failures or concrete unresolved concerns. This follows the [OpenAI model guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra) on unnecessary pauses, conflicting instructions and proportionate verification. Detailed workflows and review gates remain explicit.

- **Proportionate loading and prose compression.** Relevant, explicitly requested and workflow-required skills remain mandatory; current loaded guidance is reused and task-scoped subagents do not restart global routing. Repeated enforcement slogans, examples and warnings in using-skills, TDD, debugging, verification and review reception are condensed without changing test-first exceptions, root-cause investigation, controller findings/repair rules, review gates or evidence-based delivery. Session startup embeds the router after a neutral introduction. The configured launcher and both JSON envelopes are preserved.

- **Trimmed skill descriptions.** Upstream description tails that summarise workflow ("- requires X; evidence before assertions always") are stripped: descriptions remain compact invocation pointers, per `writing-for-agents`.

- **Prompt audit removals.** Keep these differences on a sync. `finishing-development` describes verification, review and delivery without integration, and omits the sample test commands. `subagent-driven-development` triggers on a user's choice of delegated execution. `systematic-debugging` allows a direct fix once evidence explains the failure. `why` and its investigator prompt drop the cautious-investigator role line. `teach` states its style rules without lists of banned phrases, and continues from the short answer into the full explanation. `extract-taste` has no line limit on its report. `using-jj` omits the "Never Do" list; its Git ban stays in the opening rule and Authority section, limited to repositories with a `.jj` directory.

- **Verification skills (third-party addition).** `create-verification-skill` and `maintain-verification-skill`, including the feature-map examples, are copied from [cursor/plugins](https://github.com/cursor/plugins/tree/fd268b808c786469e6dd8c8d9db864d0de4d669e/pstack/skills) at `fd268b808c786469e6dd8c8d9db864d0de4d669e`, MIT, copyright Lauren Tan. The generator remains user-invoked; the maintainer is model-reachable for scoped completion checks. Source inspection can run inline. Unreachable journeys are blocked and live proof stays with the controller. Deltas: generated paths use `<repo>/.agents/skills/verify-<app>/`; generation adds an `AGENTS.md` pointer; "git refs" becomes "VCS refs"; the maintainer's description, changed outcome, triage and final step propose uncommitted corrections and await commit instruction instead of opening a PR when run standalone; completion passes return their edits and evidence to the controller under existing authority. `verification-before-completion` requires a drive through the project verify skill, where present, to claim a feature works for a user. The maintainer adds an explicit affected-scope mode, source/live evidence reuse, and coverage expansion when shared dependencies change; full audits retain whole-map coverage. When a verification skill is missing, the maintainer reports the gap and stops.
- **Learning loop skills (third-party addition).** `correct` and `reflect`, including reflect's four reference prompts, are copied from cursor/plugins at `fd268b808c786469e6dd8c8d9db864d0de4d669e`, MIT, copyright Lauren Tan. Both remain user-invoked. `correct` presents separate proposed changes with commits awaiting instruction, names the project's `AGENTS.md`, and scopes lint/CI enforcement to consumer repositories. `reflect` uses `shared/transcripts.md` instead of Cursor transcript discovery or a digest fallback. Three lenses share one evidence and routing policy. Diagnose before remediation. Recurring gaps need an owner check and approval before edits. Keep the harness-neutral skill directory and prompt evidence. `writing-for-agents` replaces `create-skill` for routing and description edits. The separate enforcement-principle pointer and plugin-cache copy workflow stay removed. Report backlog items in the reply. Approved edits target the pack or the project's `.agents/skills/`. Generic MCP terms and the illustrative `gpt-4` name remain.
- **Understanding skills (third-party addition).** `how`, `why`, `teach` and their reference prompts are copied from cursor/plugins at `fd268b808c786469e6dd8c8d9db864d0de4d669e`, MIT, copyright Lauren Tan. All three keep `disable-model-invocation: true` so they spend zero ambient context budget; `teach` reads `../how/SKILL.md` and `../why/SKILL.md` directly and omits soft-closure continuation prompts. Answer narrow questions inline. Use history, comparisons and independent investigators where they help. Keep citations and confidence. The standalone delegation skill has been retired. `why` uses jj annotation, history and `diff_lines` revsets with documented rename limits, source-control investigator names and repository-appropriate host tools. Limit searches to sources used by the project or supplied for the question. Retain actual search and retrieval-failure reporting. Exclude the mandatory seven-source roster, missing-MCP checklist and six unused service playbooks (Datadog, Databricks, Linear, Slack, Notion and Sentry) from syncs. `teach` uses real code, intermediate values and runtime traces, with Java parallels when useful and diagrams on request.
- **`socratic-tutor` (third-party addition).** Copied from [janestreet/agent_skills](https://github.com/janestreet/agent_skills/tree/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor) at `45a7e47ad18b692e0df94df5619bc38b482f3d51`, MIT, copyright Jane Street Group, LLC; the licence is in `skills/socratic-tutor/LICENSE`. Deltas: `disable-model-invocation: true` with a human-facing description in place of upstream's trigger-phrase description, so only a typed slash command starts a session; the intent guard is replaced by a topic section, since a typed invocation already confirms intent, and the topic comes from the invocation or one question. The skill map uses an equal mean and ten-block bars.
- **`extract-taste` (third-party addition).** Copied from [ibelick/skills](https://github.com/ibelick/skills/tree/354dab8ac275c87e2096dd9ffe664126857b1c0b/skills/extract-taste) at `354dab8ac275c87e2096dd9ffe664126857b1c0b`, MIT, copyright Julien Thibeaut; the licence is in `skills/extract-taste/LICENSE`. Deltas: `disable-model-invocation: true` with a concise human-facing description, `node <skill dir>/measure.mjs` script invocation, and the relative link to the absent sibling `create-canvas` skill pointing to its upstream URL. The canvas runtime stays upstream. The checker reads optional still-image lettering declarations and preserves the website default of both typography cards. `measure.mjs` leaves controls untouched and discloses locally hidden consent dialogs for desktop and phone.
- **`blood` (third-party addition).** Copied from the skill bundled with the Blood 0.0.22 toolchain (`~/.blood/toolchains/v0.0.22/share/skill`), MIT, copyright Anomaly; the licence is in `skills/blood/LICENSE`. Its source is [anomalyco/blood](https://github.com/anomalyco/blood/tree/0d07ddcf89721ce27cff19f8a346029fc0f28937/skills/blood) at `0d07ddcf89721ce27cff19f8a346029fc0f28937` (tag `v0.0.22`), where `SKILL.md` still names 0.0.21 in two places. Deltas: a version check at the top sends readers to the toolchain's own copy when the installed compiler differs, and the generated `std.sig` and `pkg.sig` (2.2 MB, not referenced by the skill) are omitted. To update, run `blood update`, copy `SKILL.md`, `references/` and `examples/` again, and reapply the version check with the new number.
- **`show-me-your-work` (third-party addition).** Copied from cursor/plugins at `fd268b808c786469e6dd8c8d9db864d0de4d669e`, MIT, copyright Lauren Tan; the upstream licence is in `skills/show-me-your-work/LICENSE`. Deltas: the model-reachable description includes formal plans and deliberately spends context; the TSV helper, usage and template gain `run` and `scope`, and a `flock` lock serialises header creation and row appends after a real concurrent-first-write check reproduced duplicate headers. Examples carry those cells and use checkpoint phases. Every row identifies its own writer and scope, replacing upstream `start` rows and stretches, whose attribution fails with concurrent sessions. Runs use transcript ids, unused numeric suffixes after lost context, or dated fallback labels with a fresh random UUID, avoiding same-second collisions. The helper is invoked through `bash <skill dir>/scripts/log.sh` with absolute paths. The log joins `.agents/sdd/`, with create-if-absent ignore handling and user-controlled tracking. Checkpoints carry evidence beyond the state ledger. Ruling rows explain the history of decisions. Formal recovery uses the progress record. Dispatch waits use the previous duration for that role or 15 minutes, then doubling intervals. Supersession uses explicit stable line references and the latest connected correction, retaining scope/phase/decision; stop rows remain immutable. Stop/resume rules distinguish delivery from user-waiting stops, keep formal next actions in `progress.md`, and verify inherited claims. The audit samples only the selected transcript and run, adds missing events under their original scope and precedes review and the delivery stop row. Preserve the provider check, one retry and Attention format for triggered reviews. `skills/shared/transcripts.md` owns transcript discovery. Retain the separate bounded trail-review prompt, line citations, same-provider and unknown-provider handling, and delivery-only Attention format. The trial owns closure even when finishing runs. Keep configured transcript roots including `CODEX_HOME` and the filter for injected instruction and history messages.


## Upstream

```bash
jj git fetch --remote upstream
jj log -r 'upstream/main' --limit 20
jj diff --from @ --to 'upstream/main' -- skills/some-skill/SKILL.md
jj new <change-id>
```

Keep canonical skill content harness-neutral. Put harness-specific path mappings in explicit mapping docs such as `skills/shared/transcripts.md`.

## License

MIT License - see `LICENSE`.
