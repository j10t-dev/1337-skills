# Root-cause tracing

## Overview

Bugs often manifest deep in the call stack (git init in the wrong directory, file created in the wrong location, database opened with the wrong path). Fixing where the error appears only treats a symptom.

**Core principle:** Trace backward through the call chain to the original trigger, fix at the source, and protect independent boundaries and live hazards.

## When to use

- Error happens deep in execution (not at an entry point)
- Stack trace shows a long call chain
- Unclear where invalid data originated
- Need to find which test or code triggers the problem

## The tracing process

### 1. Observe the symptom
```
Error: git init failed in /Users/j10t/project/packages/core
```

### 2. Find immediate cause
**What code directly causes this?**
```typescript
await execFileAsync('git', ['init'], { cwd: projectDir });
```

### 3. Ask: what called this?
```typescript
WorktreeManager.createSessionWorktree(projectDir, sessionId)
  → called by Session.initializeWorkspace()
  → called by Session.create()
  → called by test at Project.create()
```

### 4. Keep tracing up
**What value was passed?**
- `projectDir = ''` (empty string!)
- Empty string as `cwd` resolves to `process.cwd()`
- That's the source code directory!

### 5. Find original trigger
**Where did empty string come from?**
```typescript
const context = setupCoreTest(); // Returns { tempDir: '' }
Project.create('name', context.tempDir); // Accessed before beforeEach!
```

**Root cause and fix:** Top-level variable initialisation accessed `tempDir` before `beforeEach`. Fix at the source by making `tempDir` a getter that throws if accessed before `beforeEach`.

**Boundary-discipline follow-up for this example:**
- Layer 1: `Project.create()` validates directory at the entry boundary.
- Layer 2: `WorkspaceManager` consumes the boundary-validated directory.
- Layer 3: `NODE_ENV` guard refuses `git init` outside `tmpdir`.
- Layer 4: Stack-trace logging before `git init`.

## Adding stack traces

When you can't trace manually, add instrumentation:

```typescript
// Before the problematic operation
async function gitInit(directory: string) {
  const stack = new Error().stack;
  console.error('DEBUG git init:', {
    directory,
    cwd: process.cwd(),
    nodeEnv: process.env.NODE_ENV,
    stack,
  });

  await execFileAsync('git', ['init'], { cwd: directory });
}
```

**Critical:** Use `console.error()` in tests (not logger - may not show)

**Run and capture:**
```bash
npm test 2>&1 | grep 'DEBUG git init'
```

**Analyse stack traces:**
- Look for test file names
- Find the line number triggering the call
- Identify the pattern (same test? same parameter?)

## Finding which test causes pollution

From the target project root choose an absent path and quote the pattern. Use a disposable copy for the examples or when tests may change real data. The helper runs matching files sequentially, in sorted order. Each invocation receives one relative path starting with `./`.

```bash
bash <skill dir>/find-polluter.sh watched 'src/**/*.test.ts'
bash <skill dir>/find-polluter.sh watched 'tests/*.py' -- uv run pytest
```

The default changed from npm to Bun. It requires successful exit and a fresh JUnit summary with more tests than skips. An explicit runner after `--` receives no extra flags and must fail if it cannot exercise the file. Even explicit `-- bun test` can exit zero with no runnable tests.

Read `matched` as files discovered and `executed` as invocations. Exit 0 means the complete non-empty search observed no pollution. Exit 1 identifies the invocation during which the path appeared, even when that invocation failed. Exit 2 means inconclusive, including a pre-existing watch, discovery failure, no matches or a failed run without pollution. The helper leaves the path intact. Reproduce the observation in isolation before inferring causation, especially with background writers or order-dependent failures.

## Discipline

- Never assume you know the root cause without investigation, fix only where the error appears, stop tracing after one level ("close enough"), or add workarounds at the symptom location.
- Trace back through the full call chain to the original trigger, fix at the source, and verify the regression.
- Follow `principle-boundary-discipline` and `defence-in-depth.md`: validate independent external entries, trust validated types internally, and guard mutable facts at the operation that needs them.

## Stack-trace tips

**In tests:** Use `console.error()` not logger - logger may be suppressed
**Before operation:** Log before the dangerous operation, not after it fails
**Include context:** Directory, cwd, environment variables, timestamps
**Capture stack:** `new Error().stack` shows complete call chain
