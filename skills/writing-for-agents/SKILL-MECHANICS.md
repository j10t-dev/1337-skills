# Skill mechanics

Choose who needs to start the workflow. Check support in the installed loader.

| Intended use | Frontmatter and description |
|---|---|
| Automatic selection or an explicit request | Give a precise trigger in `description`. Omit `disable-model-invocation`. |
| Explicit user command only | Set `disable-model-invocation: true`. Describe the outcome for the person choosing the command. |
| Agent-only guidance such as coding principles | Set `user-invocable: false`. Describe the decisions that require the guidance. |

Reading a file for reference is separate from invoking its workflow. A skill can point to an example in another file without running that skill. When auditing, inspect the relevant text and report findings. Preserve current flags unless changing invocation is part of the request.

Where the loader honours `disable-model-invocation: true`, other skills cannot invoke that workflow either. They can still read its files. Put rules that multiple explicit commands need in a common reference file and link to it from each command. Agent-only principles stay reachable by other skills through `user-invocable: false` without disabling model invocation.

Give an independent trigger its own skill when it needs a separate entry point. Put shared rules without a distinct trigger in an ordinary linked reference. A router should tell readers which command fits their request and respect explicit-only commands.

## Bundled scripts and body hazards

- Name a bundled script by its interpreter and `<skill dir>/` path and say which directory to run it from. An agent that changes into the skill directory to make a relative path resolve runs the script against the wrong repository, and some installers drop executable bits.
- Keep a dollar sign followed by a digit out of `SKILL.md` bodies. Some skill loaders substitute such sequences as skill arguments. Write the sequence in words; a literal example in a body would itself be substituted.
- Keep each `SKILL.md` under 20,000 bytes with load-bearing rules near the top. Some skill loaders re-attach only the first 5,000 tokens (roughly 20,000 characters) of each invoked skill after compaction, within a shared 25,000-token budget.
- An `@path` in a `SKILL.md` body attaches that file on invocation. Use it only for deliberate includes, never for a reference the reader may follow.
