# Reader-first code: detailed rules

## Flow and layout

- **Entry point first.** Place the exported operation or public contract straight after the imports wherever the language allows either order, so the reader meets what the file does before its ingredients. In a single-operation module, follow the entry point with its helpers in call order, then the types its signature names (dependencies and data shapes sit below the operation, never above). In a multi-operation module, open on the contract (type and factory), then the operations, with constants, key maps, schemas, and helpers below. Treat order as an aid to comprehension, not a mechanical sort.
- **Phases at a glance.** The entry point's body reads like a table of contents: each phase the requirement names is its own statement or call there, in requirement order, so the reader sees the whole operation without opening a helper. A phase that loops, branches, or pages through results becomes one call to a named helper holding that phase alone; a helper that absorbs a neighbouring phase hides it from the reader.

  ```ts
  /** The invoice as plain text: a header, one line per item, then the totals. */
  export function renderInvoice(order: Order): string {
    const lines = order.items.map(toInvoiceLine);
    const totals = sumTotals(lines);
    const header = formatHeader(order.customer, order.issuedOn);
    return joinSections(header, lines, totals);
  }
  ```

  Below it, `toInvoiceLine`, `sumTotals`, `formatHeader`, and `joinSections` follow in call order.
- **Co-location.** Code the reader needs together sits together. Keep each helper near its caller and each type just below the function that uses it, so plumbing types such as a dependencies object follow the operation they serve.
- **Responsibilities before files.** Cut responsibilities before splitting files. Split a file when it does two jobs that fail differently, such as rejecting a whole response versus keeping one record as unreadable. A module that needs section-divider comments is asking to be split into files.
- **Newcomer re-read.** After shrinking a module, re-read it as a newcomer. Cryptic one-word helpers and parallel pieces built differently are defects, however many lines were cut.
- **Order and vocabulary.** Once the design is sound, fix readability via renaming and reordering.
- **Visible exceptions.** Give a deliberate exception or recovery rule its own branch whose named predicate or failure says why.
- **Shape at a glance.** Lay code out so the reader tells methods, properties, and return types apart at a glance. Give parallel definitions one visual shape, reshaping irregular entries to match. Break long lines or dense one-expression bodies into named steps to avoid awkward wraps.
- **Own preconditions.** A function enforces the precondition its contract states rather than relying on every caller to pass valid inputs. This differs from re-checking a boundary type, which stays trusted (see `principle-boundary-discipline`).
- **Inline comments.** Treat inline comments as an anti-pattern: rewrite the code until it shows the fact, and comment only what code cannot express (such as a protocol quirk or binary layout). Describe code as it stands, never its past.
- **Public doc comments.** Give every exported symbol, and every public member of an exported class or service shape, one JSDoc (or language-equivalent) block at its declaration stating the sharpest caller-visible fact the signature cannot show (constraints, expected failures, side effects, ownership, invariants), never restating the name; when the signature shows everything else, write a one-line purpose that adds to the name. Re-exports rely on the original's block. Both JSDoc and inline comments describe the code as it stands, never its past: words such as "existing", "preserve", "kept for", and "still" are smells.

## Naming rules

See also [../naming-examples.md](../naming-examples.md) for worked before/after examples.

- **Literal.** Name a value by what it literally is or holds, in the reader's everyday sense of the word. Metaphors (`Vault` for a database file), process adjectives (`Captured`, `Prepared`, `ForStorage`) and abstract role words (`revision` for a timestamp) make the reader decode; `remoteUpdatedAt` says what it holds. Check each candidate's everyday reading: `position` suggests an ordinal and `Run` in a type name reads as an action. A field takes the plain noun (`record`) and lets its type carry the qualifier (`RawIndexRecord`). Stage words such as `raw` can be accurate in context; the test is whether the name tells the reader enough.
- **Intermediate data.** Name intermediate data by the operation that produced it (`ParsedIndexRecord`) or by what it is for (`RecordToSave`, `itemIdsToFetch`). Stage names stay distinct and true on every path. A participle keeps its subject: `tokenRequestResult`, `responseJson`. Add `Result` when the value may hold a failure.
- **One concept, one name.** A concept has one name everywhere: types, fields, locals, fixtures, test names, help text, error messages, the glossary, database tables and columns, stored keys, config keys, environment variables and default file names. A rename reaches inner keys and IDs, and tests use the shared identity constants. A standard mechanism takes the industry word: a cursor is a cursor. An encoded token and its decoded data share a stem (`ChangeCursor`, `ChangeCursorData`).
- **Real counterparts.** Add a qualifier such as `local`, `remote` or a service name only when its counterpart exists in the code; a saved copy of a remote value is `savedItemTimestamps`. Model only the concepts the real use has, e.g. a single-user tool has no need for accounts.
- **Product language.** Core code speaks the product's language, and the adapter translates vendor terms. Inside an adapter, the concrete format name (`firestore-response-parser`) tells the reader more than a generic word like `wire`. Data type names describe data rather than the vendor call that returned it: `QueryPage`.
- **Functions.** A function is a verb named for its whole job and its output: `createItemRecordToSave`, `resolveSettings()`. A helper that establishes a guarantee is named for it: `ensurePrivateDbPath`, `checkExistingSchema`. Lifecycle words and generic verbs (`bootstrap`, `prepare`, `preflight`) hide the result. Data gets descriptive nouns.
- **Callback parameters.** A callback or function-valued parameter gets a plain noun the reader understands (`operation`), rather than jargon (`thunk`), an adjective, a sequence word (`step`) or a word that echoes the helper's name (`attempt` inside `tryX`). A wrapper that runs caller code and turns throws into a result is named after the result library's own `try` (`tryX`).
- **Yes/no answers.** A yes/no answer is a boolean function named `should…`, `is…` or `has…`, so the method name carries the meaning: `shouldSave(): boolean`. A set of named values fits only when the values are stored, serialised, rendered or sent, when the variants carry different data, or when a third value is plausible.
- **State words.** Use the domain's precise word for a state and check its connotations: "unavailable" suggests an outage, and "missing" suggests the thing ought to exist. A normal, chosen absence gets a neutral name: `codecWithoutKey`.
- **Self-explaining.** A name that needs a comment to explain it gets renamed.
- **Files and modules.** A file is named after the main thing it provides, and when name and contents disagree the file is renamed (`open.ts` to `connection.ts`). Each module gets a concrete base name of its own; an abstract word like `source` tells the reader nothing. Specific beats conventional: an abstract conventional name (`transport`) fits only a module that really hides the mechanism, and one whose contract exposes URLs, methods and status codes is `http-client`. Name for today's code, since a possible future change is no reason for a vaguer name. A wrapper says what it adds: `requestWithIdToken()`.
- **Variants.** Name union variants by what actually separates them; a tag every variant could carry separates nothing. Name a discriminant after what the consumer does next (`more` / `last`) rather than a source flag it resembles (`done`).
- **Meaningful numbers.** A number chosen for its meaning gets a name: exit codes become `EXIT.success` and `EXIT.usage`, and a permission mask becomes `isPrivateToOwner(mode)` built from the platform's named constants. A literal stays where the number is what people type (`chmod 0o600`).

## Abstraction cost and reuse

- **Review targets.** Every review looks for duplication, existing helpers left unused and mixed responsibilities; each is a defect.
- **Shared shape.** When every call site has the same shape, extract one helper and pass in the parts that vary, so each call site states its own policy on one line. Several functions that each switch over the same union to derive one attribute become one exhaustive switch that returns them all.
- **Generic helpers.** A generic helper knows only its general job, and each caller handles its own special cases.
- **One home.** Identical production helpers live in one place. "Duplicates" that differ on edge inputs are different helpers, and merging them changes behaviour.
- **Type aliases.** Extract a type alias only when its name explains a concept to the reader.
- **One idiom per mechanism.** Use the existing import and result conventions within the authorised scope. State the semantic scope before migrating a representation. Report unrelated differences separately and wait for authority before widening the migration.
- **One source.** Every rule, closed set and mapping that two layers depend on has one source the others derive from: the validator is built from the list constant, the query from the parser's field name, and parameters take the domain type rather than a bare `string`.
- **Delete before renaming.** A wrapper whose extra fields are derivable from its contents, a bundle whose extra field nobody reads, fields written but never read, fields that duplicate another, and a nullable that is never null all get deleted rather than renamed.
- **Direct calls.** When a framework has already made a decision, such as a command parser choosing the command, call the operation from its callback. When a union is built in one place only so another can switch on it to choose a function, call the function directly. Unions carry real outcomes the program handles differently (`archived | conflict | not_found`).
- **Misusable parameters.** Within a planned API change, remove parameters that callers can only misuse. Retain coverage for the supported behaviour.
- **Reuse first.** Before writing code, check whether the codebase, runtime, or installed libraries already provide the behaviour (comparing input guarantees, failure behaviour, side effects, and edge cases, not just shape). Reuse matching operations directly and write only what is missing; apply the same check during review. Use schema libraries for standard formats (keeping hand-written parsers outside them), platform facilities for date-time, transactions, resource cleanup, and test mocks, and parser libraries' own handling for configuration and arguments.
- **Libraries.** Adopt a library for a codebase-wide pattern rather than tidying one site; prefer high-quality reputable libraries over hand-rolling. Taking the useful part of a framework without its architecture is fine when shipping comes first.
- **Tooling.** Every tool earns its place by what it enforces, not its size; prefer maintained standard tools over hand-rolled scripts. Relax a lint rule that pushes code towards worse patterns and put the preference in project instructions instead. When a change removes a class of defect, add a gate so it stays gone.
- **Current docs.** Read current documentation and installed types before reworking an adapter.
For error design or recovery read [failures and compatibility](failures-and-compatibility.md).

## Scope and size

- **Requirement fit.** Complexity matches the requirement; build what the task needs and stop there.
- **Shown threats.** Before building a safety mechanism, name the threat and show it occurs. A fact that can change after parsing, such as live authorisation, resource state or a destructive operation's destination, is a shown threat, so its guard at the point of effect stays (see `principle-boundary-discipline`). A failure reproduced against your own fake shows an assumption, not a bug. Defensive copies guard against a caller actually seen mutating.
- **Demonstrated need.** History, revisions, retention schedules, expiry and restore workflows wait for a demonstrated need.
- **Fewer lines, more readable.** Fewer lines and more readable is the tiebreaker, and deletion is progress. An improvement that adds lines justifies them, and a change that grows explains the growth split into production, tests and annotations. A behaviour regression vetoes a swap. Rank review findings by how much code and how many concepts they remove; more files, injectable streams and extra flags are costs to justify.
- **Finished and minimal.** Aim for a minimal finished tool, then stop building.
- For persisted values or external consumers use [compatibility guidance](failures-and-compatibility.md#compatibility).
