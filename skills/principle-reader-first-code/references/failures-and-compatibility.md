# Failures and recovery

- **Failures.** Report failures directly rather than wrapping them in a discarded value; treat an unknown outcome as a failure. Let bugs propagate to the process boundary by catching only expected failures (never turning a type or range error into an expected kind like I/O failure), using one policy across symmetric paths. Give each error variant a literal code or tag with typed detail fields (operation, safe identifiers, reason), never a free-form details record.
- **Failure output.** Map a failure union to exit codes and messages in one module with one exhaustive switch per mapping (in Effect, one `catchTags` per mapping). Generate each error kind's messages in one formatter function (different kinds may look different). Escaping untrusted text probably belongs in one place, where it is composed into an output line, with one rule for every source.
- **Error messages.** Name the failed operation or outcome, give the most specific safe reason known, and offer a way forward (correct input, retry when safe, or inspect the named resource when uncertain). Reassure only about what code proves was unaffected. Keep tone calm and direct in domain words, without blame, jokes, apologies, or implementation jargon, starting with text searchable in source (such as `No note has ID ${noteId}. List the notes to find its ID, then run the command again.`).

Retry only when repeating the operation is safe. If an effect may already have occurred, reconcile the actual state first.

## Compatibility

Check for users, installs and persisted data before removing a contract. Before release, with no consumers, prefer a direct rename. Preserve tolerances for external data and assess migration needs for existing installations. Report corrupt data locally. Obtain permission before resetting stored values, even during development.
