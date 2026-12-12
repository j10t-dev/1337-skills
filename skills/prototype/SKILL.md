---
name: prototype
description: Use when the user wants a throwaway prototype to sanity-check whether a state model or logic feels right, or explore what a UI should look like.
---

# Prototype

A prototype is **throwaway code that answers a question**. The question decides the shape.

## Pick a branch

Identify which question is being answered, using the user's prompt, the surrounding code, or by asking if the user is around:

- **"Does this logic / state model feel right?"** -> read [LOGIC.md](LOGIC.md).
- **"What should this look like?"** -> read [UI.md](UI.md).

The two branches produce very different artefacts, so getting this wrong wastes the whole prototype. If the question is genuinely ambiguous and the user isn't reachable, default to whichever branch better matches the surrounding code (a backend module -> logic; a page or component -> UI) and state the assumption at the top of the prototype.

## Rules that apply to both

1. **Throwaway from day one, and clearly marked as such.** Locate the prototype code close to where it will actually be used (next to the module or page it's prototyping for) so context is obvious, but name it so a casual reader can see it's a prototype, not production. For throwaway UI routes, obey whatever routing convention the project already uses; don't invent a new top-level structure.
2. **Trivial to run.** A UI prototype starts from one command in the project's task runner: `bun <path>`, `uv run <path>`, `pnpm <name>`, etc. A logic demo is a single HTML file the user double-clicks. Either way, no thinking required to start it.
3. **Isolate state.** Use memory. For a persistence question use an authorised scratch store. Preserve existing data and authentication.
4. **Use [test-driven development](../test-driven-development/SKILL.md).** A throwaway prototype can skip test-first only with permission. Keep the demonstration small.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render the full relevant state so the user can see what changed.
6. **Hand back the decision.** Show a working prototype or mock-up for UI choices. Record the chosen behaviour, reasons and location of the demonstration. Stop there unless implementation is authorised. Follow the normal development workflow for product changes. Obtain explicit permission before VCS operations or deleting any artefact.
