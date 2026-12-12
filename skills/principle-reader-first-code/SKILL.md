---
name: principle-reader-first-code
description: "Use when writing, changing, naming or reviewing code in any language, including one-line edits. Read-only investigation alone does not trigger this skill."
user-invocable: false
---

# Reader-first code

Code explains itself to the long-term maintainer. The bar is whether a strong developer from another typed language follows it at a glance, not whether the compiler accepts it. Concepts cost the reader more than lines: every type, wrapper, union, helper, and parameter is one more thing to hold in mind.

Read the disclosed references only when their branch applies:

- Structure and responsibility decisions use [flow and layout](references/details.md#flow-and-layout).
- Naming decisions use [naming rules](references/details.md#naming-rules) and [examples](naming-examples.md).
- Before introducing an abstraction, check [reuse and cost](references/details.md#abstraction-cost-and-reuse) and [scope](references/details.md#scope-and-size). Keep migrations within the approved scope.
- For errors, recovery, stored data or compatibility, use [failures and compatibility](references/failures-and-compatibility.md).
- Writing, changing or reviewing tests: [writing-good-tests.md](../test-driven-development/writing-good-tests.md)

## Core defaults

1. **Entry point first, phases at a glance.** Put the exported operation or public contract right after imports wherever the language allows either order, with its body reading like a table of contents in requirement order and helpers plus supporting types following in call order below.
2. **Public doc comments, no inline clutter.** Give every exported symbol and public member a concise doc block stating caller-visible constraints, failures, side effects or invariants (never restating the name or describing past code); re-exports rely on the original's block. Treat inline comments as a last resort for facts code cannot express.
3. **One concept, one literal name.** Use literal domain nouns and whole-job verbs everywhere (types, fields, tests, errors, stored keys, glossary). Avoid metaphors, generic lifecycle verbs (`prepare`, `bootstrap`), and unnecessary qualifiers.
4. **Reuse first, one idiom per mechanism.** Check existing codebase, runtime and installed libraries before writing code. Keep the established import and error conventions. Limit simplification and style changes to the authorised scope.
5. **Typed, actionable failures.** Catch only expected failures, tag each variant with typed context, map failures to exit codes and messages in one place, and write calm, searchable error messages naming the failed operation, reason and next step.
6. **Earned size and zero speculative compatibility.** Build for the requirement and shown threats only. Fewer lines and more readable is the tiebreaker; before a first release with no external users, rename directly rather than adding migrations or shims. Keep tolerances for third-party data and point-of-effect guards for live authorisation, resource state or destructive targets.
7. **Tests read as specifications.** Nested `describe` groups, `GIVEN … WHEN … THEN …` names matching assertions, whole-value assertions, and local scenario fixtures.

## Five review questions

Check every non-trivial change against these before calling it done:

- "Does the file open on what it does, and does the entry point read as its phases?" If the reader meets ingredients first, reorder.
- "Would the reader know what this holds or does from its name alone, without a comment or a lookup?" If not, rename.
- "What would the reader lose if this type, wrapper, union, helper or parameter were deleted?" If nothing, delete it.
- "Could the reader learn the behaviour from the tests alone?" If not, rewrite them as specifications.
- "Which requirement or demonstrated threat does each added line serve?" Cut the lines that serve neither.
