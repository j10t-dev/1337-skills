---
name: typescript-best-practices
description: Use when implementing or changing TypeScript code, designing TypeScript types or APIs, or reviewing TypeScript code changes. Read-only investigation alone does not trigger this skill.
---

# TypeScript best practices

Invoke [reader-first code](../principle-reader-first-code/SKILL.md) for TypeScript work and [type system discipline](../principle-type-system-discipline/SKILL.md) for models, contracts and type correctness.

## Choose the project conventions

For a new project or one without production TypeScript, start with Effect and install `effect` first. In an established project follow its instructions and current stack, including plain Promises and throws. A style difference alone never authorises a migration.

When writing or reviewing Effect code, read [Effect conventions](references/effect.md). For lint, format or compiler configuration consult [the tooling baseline](references/tooling-baseline.md).

## Types and boundaries

- Model variants with a literal discriminant and handle every case. Use exhaustive switch checking or the [language fallback](../principle-type-system-discipline/SKILL.md#patterns).
- Derive types from their source. Prefer `satisfies` for checked literals. Define closed sets once as a constant and derive both the union and decoding rules.
- Use the [boundary rules](../principle-boundary-discipline/SKILL.md#provenance-decides-validation) for external adapters, parsing and validation. Decode untrusted data from `unknown`. Keep the decoder private and expose the domain parser.
- Validate constraints when constructing a value. A numeric duration can be negative or non-finite. Use the [cast protocol](../principle-type-system-discipline/SKILL.md#patterns) only for an established invariant the compiler cannot see.
- Keep plain arrays while operations are total. For a lookup that may miss, handle absence explicitly. Use branded values for distinct identifiers.
- **Generic cost.** Generic machinery must earn its cost: avoid four or more nested generic layers, drop any type parameter every implementer erases with overloads, and spell a union out instead of a distributive conditional type. Replace per-variant overloads with one generic signature over a variant-keyed record of parsers so per-variant code becomes a loop. Generic pass-through wrappers wait for a second caller; branded types and `[Symbol.dispose]` are fine.

## Functions and diagnostics

- Declare return types on functions and callbacks you write or refactor. Use the project’s established error handling and optional-value representations.
- **Structured telemetry.** Prefer structured logger diagnostics with enough context to debug from an id. No `console.log` in shipped code.
- **Real tests.** Do not mock what you can run. Prefer the framework's real test primitives with leak/disposable checks, and verify UI in a running build. Mock only what you cannot run locally.
- **Object args.** Use a positional parameter for one self-explanatory value, and an object for multiple contextual or otherwise ambiguous inputs. Skip allocation on hot paths (per-frame render, tokenisers, parsers).
- **Yes/no predicates.** Use `shouldX(): boolean` instead of a two-literal union compared with `===` (rule and exceptions in `principle-reader-first-code`).
- **Collections.** Use array methods (`filter`, `map`, `find`, `some`, `reduce`) to build, filter, project, search, and aggregate: `filter` then `map`, using `flatMap` only when one input yields several outputs; no lazy `values().filter().map().toArray()` chains. Use explicit loops for awaited I/O, transactions, early-exit parsing, pagination, stateful grouping, and linked traversal. Eager passes are fine at ordinary sizes. When `find` replaces a loop, the first match still decides.
- Use a switch for multi-state unions and a simple guard for a two-way decision.

For a concrete Effect example, including the checked duration constructor, see [worked patterns](references/patterns.md).
