---
name: typescript-best-practices
description: Use when implementing or changing TypeScript code, designing TypeScript types or APIs, or reviewing TypeScript code changes. Read-only investigation alone does not trigger this skill.
---

# TypeScript best practices

When changing or reviewing domain models, type contracts, or type-related correctness, invoke `principle-type-system-discipline`. Routine TypeScript edits use the conventions here without loading unrelated skills.

When writing, changing, or reviewing TypeScript, invoke `principle-reader-first-code`.

Before writing Effect code, read `node_modules/effect/AGENTS.md` completely and follow its links when needed; search `node_modules/effect/src` for anything it does not cover. Two rules here override that guide: no catch-all `Effect.catch`, and `bun:test` in place of `@effect/vitest`.

## Setup, telemetry, and tests

- **Library choice.** A new codebase (being created, or with no production TypeScript yet) starts on Effect: install `effect` first. Any other codebase keeps its established approach (another library or plain Promises and throws) and follows its own `AGENTS.md`; where it differs from the rules below, it wins.
- **Imports.** Import stable Effect modules from the `"effect"` root in one declaration, and unstable modules from their narrow public entrypoint. Use the same form in source and tests.
- **Structured telemetry.** Prefer structured logger diagnostics with enough context to debug from an id. No `console.log` in shipped code.
- **Real tests.** Do not mock what you can run. Prefer the framework's real test primitives with leak/disposable checks, and verify UI in a running build. Mock only what you cannot run locally.

## Types and modelling

- **Discriminated unions.** Model variants with a `_tag` literal discriminant, matching `Schema.TaggedError`, `Schema.TaggedStruct`, and `catchTags`, so impossible states cannot be represented. No optional-field bags.
- **Branded types.** Apply `Schema.brand("X")` on the base schema; create branded values by decoding, never by `as`.
- **Constructive modelling.** Build the shape so illegal values cannot be constructed: `Array.NonEmptyReadonlyArray<T>` for non-empty, `[T, T][]` for even length, `start` plus `duration` for a range, rather than runtime guards or wishes for refinement types.
- **Simplest total type.** Keep `T[]` while every operation on it stays total. Strengthen to `Array.NonEmptyReadonlyArray<T>`, or return an `Option`, only where the loose type forces `!`, a cast, or a "should never happen" throw.
- **`unknown` over `any`.** External data is `unknown`; `any` disables type checking everywhere it touches.
- **No `as` casts.** A type assertion parses nothing. Cast only where TypeScript cannot express an invariant already established at runtime, following the protocol in `principle-type-system-discipline` (examples: `No as casts` in `references/patterns.md`).
- **Narrowing hierarchy.** `_tag` switch > `in` operator > `Predicate` helpers, `instanceof` > user-defined type guard > `as`.
- **Type guards.** Domain guards verify their claim and are named `isX` or `hasX` (yes/no predicates follow their own rule). Take primitive and structural checks from `Predicate` (`isString`, `isObject`, `hasProperty`).
- **Exhaustiveness.** Write a `case` per variant with no `default`, enforced by lint (fallbacks in `references/patterns.md`). Error channels handled with `catchTags` keep unhandled tags in their type so a new failure is a type error.
- **`satisfies` over `as`.** Validates the value without widening literal types.
- **Boundary validation.** Parse incoming data with `Schema` into a named domain type; keep the decoder private to the adapter and export a domain-named parser over the input type callers hold. Invoke `principle-boundary-discipline` when changing boundary parsing, validation, or external adapters.
- **Schema-derived types.** Reach for `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited`, and `typeof` before declaring a new interface.
- **Closed sets.** Use an `as const` array or object with a derived type, and `Schema.Literals` over the same constant for decoding, instead of `enum`.
- **Generic cost.** Generic machinery must earn its cost: avoid four or more nested generic layers, drop any type parameter every implementer erases with overloads, and spell a union out instead of a distributive conditional type. Replace per-variant overloads with one generic signature over a variant-keyed record of parsers so per-variant code becomes a loop. Generic pass-through wrappers wait for a second caller; branded types and `[Symbol.dispose]` are fine.
- **One meaning per value.** Use `Option` in place of `null` inside the app. Type a constant field as its literal (`version: 1`).

## Effect workflows, errors, and services

- **Workflows.** Use `Effect.gen` (or generator-based `Effect.fn` for reusable functions) for dependency retrieval, sequential steps, branches, loops, and early returns. Use `.pipe` for error translation, retry, timeout, tracing, logging, dependency provision, and a single pure transform. Convert several dependent `map`/`flatMap`/`andThen` steps into a generator, never replacing one clear transform with a generator. If a `.pipe` inside a generator starts coordinating effects or branching, move it into the generator (examples: `Workflows` in `references/patterns.md`).
- **Errors.** Model expected failures as `Schema.TaggedError` classes carrying typed context (operation identifiers, plus a classified reason where the cause changes the next step). `catchTags` names every known tag, an already-correct error passes through unchanged, and nothing catches all; use `mapError` only when the whole channel has one meaning (examples: `Errors` in `references/patterns.md`).
- **Throwing APIs.** Wrap each throwing call individually with `Effect.try` or `Effect.tryPromise` into a tagged error. Prefer a non-throwing API option (`lstatSync(path, { throwIfNoEntry: false })`). Keep branches visible only for policy: record and continue, accumulate, or recover.
- **Optional values.** Use `Option` for every optional field, parameter, and return inside the app, including lookups that may miss (`Array.findFirst`). Convert nullable or optional external input to `Option` at the boundary and encode back only where an external contract requires it.
- **Services.** Model a capability as a `Context.Service` with its shape written inline (even for one method) and its Layer as a static member (`Database.layer`); refer to the shape's type as `Database["Service"]`. Name multiple implementations for what differs (`Database.layerSqlite`, `Database.layerInMemory`). Code yields the services it needs and the composition root provides them via Layers; never pass a service as a plain argument (examples: `Services` in `references/patterns.md`).
- **Guard runs.** When the result library supports yielding errors directly, write a failing precondition as `if (...) { yield* new NamedError(...); }` so condition and failure stay visible together. Introduce a helper only when it owns reusable domain behaviour beyond adapting a failure.
- **`async`.** Prefer marking every Promise-returning function `async` where Promises remain at the edges.

## Functions and control flow

- **Object args.** Use a positional parameter for one self-explanatory value, and an object for multiple contextual or otherwise ambiguous inputs. Skip allocation on hot paths (per-frame render, tokenisers, parsers).
- **Return annotations.** Declare the return type on every function and callback: generator functions declare `Effect.fn.Return<A, E, R>`, and inline callbacks passed to `map`, `catchTags`, and similar declare theirs. Add missing annotations to code you write or refactor; where a type is not in view, write the closest type supported by code in view rather than omitting it or asking.
- **Yes/no predicates.** Use `shouldX(): boolean` instead of a two-literal union compared with `===` (rule and exceptions in `principle-reader-first-code`).
- **Collections.** Use array methods (`filter`, `map`, `find`, `some`, `reduce`) to build, filter, project, search, and aggregate: `filter` then `map`, using `flatMap` only when one input yields several outputs; no lazy `values().filter().map().toArray()` chains. Use explicit loops for awaited I/O, transactions, early-exit parsing, pagination, stateful grouping, and linked traversal. Eager passes are fine at ordinary sizes. When `find` replaces a loop, the first match still decides; lookups that may miss return `Option` (`Array.findFirst`).
- **Branch choice.** Use `switch` for multi-state unions (slightly preferred for other two-state unions too), and `if` for `Option` and tagged-outcome guards.

When creating or changing lint, format, compiler, or CI settings, read `references/tooling-baseline.md`.

Worked code examples for these rules live in `references/patterns.md`.
