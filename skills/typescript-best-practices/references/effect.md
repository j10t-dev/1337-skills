# Effect conventions

Before writing Effect code, read `node_modules/effect/AGENTS.md` completely and follow its links when needed; search `node_modules/effect/src` for anything it does not cover. Two rules here override that guide: no catch-all `Effect.catch`, and `bun:test` in place of `@effect/vitest`.

- **Imports.** Import stable Effect modules from the `"effect"` root in one declaration, and unstable modules from their narrow public entrypoint. Use the same form in source and tests.
- **Discriminated unions.** Model variants with a `_tag` literal discriminant, matching `Schema.TaggedError`, `Schema.TaggedStruct`, and `catchTags`, so impossible states cannot be represented. No optional-field bags.
- **Branded types.** Apply `Schema.brand("X")` on the base schema; create branded values by decoding, never by `as`.
- **Simplest total type.** Keep `T[]` while every operation on it stays total. Strengthen to `Array.NonEmptyReadonlyArray<T>`, or return an `Option`, only where the loose type forces `!`, a cast, or a "should never happen" throw.
- **Narrowing hierarchy.** `_tag` switch > `in` operator > `Predicate` helpers, `instanceof` > user-defined type guard > `as`.
- **Type guards.** Domain guards verify their claim and are named `isX` or `hasX` (yes/no predicates follow their own rule). Take primitive and structural checks from `Predicate` (`isString`, `isObject`, `hasProperty`).
- **Exhaustiveness.** Write a `case` per variant with no `default`, enforced by lint (fallbacks in `patterns.md`). Error channels handled with `catchTags` keep unhandled tags in their type so a new failure is a type error.
- **Boundary validation.** Parse incoming data with `Schema` into a named domain type; keep the decoder private to the adapter and export a domain-named parser over the input type callers hold. Invoke `principle-boundary-discipline` when changing boundary parsing, validation, or external adapters.
- **Closed sets.** Use an `as const` array or object with a derived type, and `Schema.Literals` over the same constant for decoding, instead of `enum`.
- **Return annotations.** Declare the return type on every function and callback: generator functions declare `Effect.fn.Return<A, E, R>`, and inline callbacks passed to `map`, `catchTags`, and similar declare theirs. Add missing annotations to code you write or refactor; where a type is not in view, write the closest type supported by code in view rather than omitting it or asking.

## Effect workflows, errors, and services

- **Workflows.** Use `Effect.gen` (or generator-based `Effect.fn` for reusable functions) for dependency retrieval, sequential steps, branches, loops, and early returns. Use `.pipe` for error translation, retry, timeout, tracing, logging, dependency provision, and a single pure transform. Convert several dependent `map`/`flatMap`/`andThen` steps into a generator, never replacing one clear transform with a generator. If a `.pipe` inside a generator starts coordinating effects or branching, move it into the generator (examples: `Workflows` in `patterns.md`).
- **Errors.** Model expected failures as `Schema.TaggedError` classes carrying typed context (operation identifiers, plus a classified reason where the cause changes the next step). `catchTags` names every known tag, an already-correct error passes through unchanged, and nothing catches all; use `mapError` only when the whole channel has one meaning (examples: `Errors` in `patterns.md`).
- **Throwing APIs.** Wrap each throwing call individually with `Effect.try` or `Effect.tryPromise` into a tagged error. Prefer a non-throwing API option (`lstatSync(path, { throwIfNoEntry: false })`). Keep branches visible only for policy: record and continue, accumulate, or recover.
- **Optional values.** Use `Option` for every optional field, parameter, and return inside the app, including lookups that may miss (`Array.findFirst`). Convert nullable or optional external input to `Option` at the boundary and encode back only where an external contract requires it.
- **Services.** Model a capability as a `Context.Service` with its shape written inline (even for one method) and its Layer as a static member (`Database.layer`); refer to the shape's type as `Database["Service"]`. Name multiple implementations for what differs (`Database.layerSqlite`, `Database.layerInMemory`). Code yields the services it needs and the composition root provides them via Layers; never pass a service as a plain argument (examples: `Services` in `patterns.md`).
- **Guard runs.** When the result library supports yielding errors directly, write a failing precondition as `if (...) { yield* new NamedError(...); }` so condition and failure stay visible together. Introduce a helper only when it owns reusable domain behaviour beyond adapting a failure.
- **`async`.** Prefer marking every Promise-returning function `async` where Promises remain at the edges.

Use [worked examples](patterns.md) when a concrete pattern is needed.
