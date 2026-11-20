---
name: principle-type-system-discipline
description: "Use when changing or reviewing domain models, type contracts, or type-related correctness. Routine typed-code edits and read-only investigation alone do not trigger this skill."
user-invocable: false
---

# Type system discipline

The type checker is a proof assistant. Use it to eliminate impossible states, mismatched primitives, and unhandled variants at compile time. A case the types let you ignore becomes a runtime failure the compiler could have stopped. Prefer defining errors and special cases out of existence over proliferating handlers; unrepresentable states, total functions, and interface redesign (the patterns below) are the tools.

Applies to any typed language. Skills like `typescript-best-practices` ground it in specific syntax.

## Patterns

- **Make illegal states unrepresentable.** Model variants as sum types, never as a bag of optional fields where contradictory combinations compile. For example, `{ completed: boolean; completedAt?: Date }` admits `completed: true; completedAt: undefined`; derive the boolean from `completedAt !== null`, or model variants as `{ kind: 'open' } | { kind: 'done'; at: Date }`. If a bug makes you ask "can this combination actually happen?", the type is too loose.
- **Types are constructions, not restrictions.** Build the type up from legal values instead of carving them out of a looser type with checks. A non-empty list is a head plus a rest, not a list with a length check; a valid time range is a start plus a duration, not two timestamps you must keep ordered; a list of pairs is an even-length list if you interpret it that way. Choose the shape that cannot build the illegal value and expose the interface callers need on top.
- **Brand semantic primitives.** `UserId` and `OrderId` are strings underneath but must not be interchangeable. Use branded intersections in TypeScript, `NewType` in Python, single-field records in Java, or defined types (`type UserID string`) in Go. Validate once at creation and trust downstream.
- **External data is untyped until parsed.** Parse RPC payloads, JSON, IPC messages, CLI args, config files, environment variables, and database rows at every boundary into the typed model. Invoke `principle-boundary-discipline` when changing boundary parsing, validation, or external adapters.
- **Don't lie to the type system.** Casts, unsafe coercions, and assertion functions bypass the compiler and turn into runtime crashes. If the compiler cannot prove a fact, prove it by validating, narrowing, or refining the model. Convenience and "this callback always passes that type" are not evidence.
  - **Cast protocol (only when unavoidable):** allowed only at the smallest spot where a runtime invariant already holds, the value was not widened by an earlier step of your own code (except a private store behind a typed API, such as a registry's `Map<symbol, unknown>`), and the type system cannot express it.
  - Keep the cast to one expression as close to origin as possible, using a direct assertion (chaining through `unknown`/top only when the type system says the two types do not overlap).
  - Place directly above it: a `// SAFETY:` comment stating origin, guaranteeing invariant, and why the type system cannot see it; a `Verified by:` line naming the tests that fail if the invariant breaks; and the narrowest suppression for exactly the lint rules that fire.
- **Exhaustive matching is the toolchain's job.** Adding a variant to a sum type must fail validation at every unhandled match:

  | Language | Idiom |
  |---|---|
  | TypeScript | One `case` per variant with no `default`, enforced by `switch-exhaustiveness-check`. Without that rule, declare a non-`void` return type for value switches and put `assertNever(value)` after `void` statement switches. |
  | Python | End `match` with `case _: assert_never(value)` so the type checker flags a missing variant. |
  | Java | `switch` over a sealed type with one `case` per permitted subtype and no `default` fails to compile when one is missing. |
  | Go | Rely on `gochecksumtype` for type switches over a sealed interface (unexported marker method) and `exhaustive` for switches over enum constants. |

- **Derive types from authoritative schemas.** Derive shapes from protobuf, OpenAPI, GraphQL, database migrations, or design-system token files instead of hand-rolling parallel types that drift.
- **Strengthen a type only where partiality appears.** A runtime assertion, null check, or "should never happen" throw marks a too-weak type; push that check into the type, then stop. The type system's job is to track the cases each use site must handle, not to describe the data as precisely as possible. Prefer total functions (`sum` of an empty list is `0`, so it takes a plain list; `head` has no answer, so it demands non-empty). Extra precision costs reuse and ceremony without buying safety.

**The tests:**

- "Can I write a comment explaining when this combination of fields is valid?" If yes, the type is too loose. Split it into a sum type.
- "Do two of my function arguments share a primitive type but mean different things?" Brand them.
- "Where did this `any`, this `as`, this `assertNotNull` come from?" Trace it to the boundary and validate there instead.
- "If a new variant is added next month, will lint or the compiler tell the next agent where to add a case?" If no, the match isn't exhaustive.
- "Is this type duplicating a shape another file owns?" Derive instead.
- "Am I strengthening this type to keep an operation total, or just to be more precise?" If nothing would otherwise panic, keep the plain type.
