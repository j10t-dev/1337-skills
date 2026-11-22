# Tooling baseline

Each setting here backs a code rule. Settings without a rule behind them, such as semicolons, quotes or file-name case, are left to the project. The recipe at the end applies the whole baseline to a repository.

## Format

Format with `bun fmt` (Bun 1.4.4 or later). Choose the print width once and commit it as `.oxfmtrc.json`, which `bun fmt` reads:

```json
{ "printWidth": 120 }
```

Point the `format` and `format:check` scripts at code-file globs, such as `bun fmt --check 'src/**/*.ts'`. Given a bare directory, `bun fmt` also rewrites the CSS, HTML, JSON and Markdown inside it, and a bare `'*.ts'` matches at every depth.

Files that must stay ES5, such as Pebble phone scripts, need an override, because the default trailing commas in call arguments are ES2017 syntax: `"overrides": [{ "files": ["src/pkjs/**/*.js"], "options": { "trailingComma": "es5" } }]`.

## Lint

Lint with oxlint in type-aware mode: `oxlint --type-aware`. Type-aware mode needs `oxlint-tsgolint`, and it also turns on oxlint's type-aware correctness rules, such as `no-floating-promises`, `await-thenable` and `unbound-method`. Pin all three packages exactly, because the JS plugin API is still alpha and oxlint and `@oxlint/plugins` must move together:

```sh
bun add -d --exact oxlint@1.82.0 @oxlint/plugins@1.82.0 oxlint-tsgolint@7.0.2002
```

The rules that back code rules:

```json
{
  "categories": { "correctness": "error" },
  "rules": {
    "curly": "error",
    "typescript/no-explicit-any": "error",
    "typescript/explicit-function-return-type": [
      "error",
      {
        "allowExpressions": false,
        "allowTypedFunctionExpressions": false,
        "allowHigherOrderFunctions": false,
        "allowDirectConstAssertionInArrowFunctions": false
      }
    ],
    "typescript/switch-exhaustiveness-check": ["error", { "allowDefaultCaseForExhaustiveSwitch": false }]
  }
}
```

- `curly` braces every control-flow body.
- `no-explicit-any` keeps external data `unknown` until it is decoded.
- `explicit-function-return-type` makes every function and callback declare what it produces.
- `switch-exhaustiveness-check` reports a missing `case` when a variant is added, and reports a `default` arm on a switch that already covers every variant. It only runs in type-aware mode. typescript-eslint uses the same rule name. The idiom is in `patterns.md`.

### Escape valve for return types

When the annotations on typed callbacks become noise, relax the rule with `allowTypedFunctionExpressions: true` for the whole project, in place of leaving annotations out case by case.

### Anti-slop

The anti-slop oxlint plugin from https://github.com/dmmulroy/anti-slop enforces the type-discipline and test rules in this skill: no chained or unexplained type assertions, no known-value widening, no conditional empty-object spreads, no accumulator copies in `reduce`, no object parameters and no module mocking. It is vendored into the repository at `tools/oxlint/anti-slop` and loaded through `jsPlugins`.

`anti-slop/no-module-mocking` keeps mocks flowing through ports. It reports `mock`, `doMock` and `unstable_mockModule` called on Vitest's `vi` or Jest's `jest`. bun:test's `mock.module` is kept out by review, as `writing-good-tests.md` in `test-driven-development` describes.

## Compiler

`tsconfig.json`:

```json
{
  "compilerOptions": {
    "strict": true,
    "noEmit": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noImplicitOverride": true,
    "verbatimModuleSyntax": true
  }
}
```

Type check with `bun check`, which reports the same errors as `tsc --noEmit`; pass `-p` once per extra tsconfig. `noEmit` belongs in the tsconfig, not on a command line: oxlint's type-aware mode reads the tsconfig and rejects `allowImportingTsExtensions` without it. A package script named `check` or `fmt` shadows the matching Bun command, so name the scripts `typecheck` and `format`. knip reads `bun check` and `bun fmt` as binaries: add `"ignoreBinaries": ["check", "fmt"]` to `knip.json`.

## Dead code

Run `knip`, with an empty report as a required check.

## No CI by default

The required checks run locally through the `typecheck`, `lint`, `format:check` and test scripts. Do not add CI workflows unless the user asks for them.

## Recipe

Apply the baseline to a repository in this order.

1. **Vendor anti-slop.** Follow upstream's `skills/install-anti-slop/SKILL.md` at commit `c44ef22ca116d0ba62a3ff663a0bd13a3f3fa40b`: from the repository root, run its `scripts/install.mjs`, which copies the plugin into `tools/oxlint/anti-slop`. Delete the Effect plugin and the readable-spacing rule with its vendored ESLint Stylistic code, and record the commit and both deletions in `tools/oxlint/anti-slop/UPSTREAM.md`. For an existing copy, follow upstream's `references/update.md` instead.
2. **Install pinned tools.** Run the `bun add` line from Lint. Remove the formatter and linter the baseline replaces, such as Biome, Prettier, ESLint or oxfmt, with their configuration files.
3. **Write `.oxlintrc.json`.** Take upstream's step 3 agent-tooling `ignorePatterns` and `jsPlugins` entry. From its rule list, leave out `require-readable-spacing` (deleted in step 1), `no-array-filter-map`, whose preferred lazy iterator chain fails in browsers without iterator helpers, and `no-runtime-typeof`, the three `no-unknown-*` rules and `no-unsafe-dictionary-type`. Those last five assume a schema library decodes every boundary value, and they forbid the `typeof` checks and `unknown` parameters that a hand-written decoder needs. Enable them only in a repository that decodes with a schema library. Add `"plugins": ["typescript", "unicorn", "oxc"]`, the correctness category and the rules from Lint.
4. **Stage expensive rules.** Count the violations of `explicit-function-return-type`, `anti-slop/require-safety-comment-for-type-assertion` and `anti-slop/no-shape-in-symbol-names`. A rule with hundreds of violations starts as `"off"` and is turned on in its own later change. Every other rule is fixed now.
5. **Write `.oxfmtrc.json`.** Set the print width, add `"ignorePatterns": ["tools/oxlint/anti-slop/**"]` so no format glob rewrites the vendored code, and add the ES5 override when the repository has ES5 files.
6. **Set scripts.** In `package.json`, set `"lint": "oxlint --type-aware"`, set `format` and `format:check` to `bun fmt` and `bun fmt --check` with code-file globs, and set `typecheck` to `bun check` with one `-p` per extra tsconfig. Delete any `check` or `fmt` script.
7. **Fix the tsconfig and knip.** Add `noEmit` to every tsconfig and the knip `ignoreBinaries` entry.
8. **Format, then fix.** Run `bun run format`, then `bun run lint --fix`, and review the fix diff, because some autofixes change behaviour. Fix the remaining errors in code. Use `// oxlint-disable-next-line <rule> -- <reason>` only where a fix would harm correct code, and never disable a rule in `.oxlintrc.json` to make the count reach zero.
9. **Verify.** `lint`, `format:check`, `typecheck` and the tests must pass, and `jj diff --stat` must show no reformatted non-code files and no changes under `tools/oxlint/anti-slop` other than step 1.
