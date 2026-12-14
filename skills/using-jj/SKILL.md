---
name: using-jj
description: Use when performing any version control operation in a jj (Jujutsu) repository, or when about to reach for a git command
---

# Using jj (Jujutsu)

**Use `jj` exclusively. Never run raw `git` commands.**

## Mental Model

- No staging area — working copy changes are automatically part of `@`
- `@` = working copy commit; `@-` = its parent
- No current branch — work headlessly, assign bookmarks afterward
- History rewriting (`jj squash`, `jj rebase`) is routine, not advanced
- Conflicts don't block — stored in commits and resolved later

## Core Commands

| jj | Does what | Git analogy |
|---|---|---|
| `jj st` | status | `git status` |
| `jj log` | visual change tree | `git log --graph` |
| `jj diff` | diff of `@` | `git diff HEAD` |
| `jj new` | new empty child of `@` | start a new commit |
| `jj describe -m "..."` | set message on `@` | `git commit --amend -m` |
| `jj commit -m "<subject>"` | Describe accepted `@` and create a new empty child | `git commit -m` |
| `jj squash` | fold `@` into parent | `git commit --amend` |
| `jj split -- <file>` | split `@` into two changes | `git add -p` + commit |
| `jj edit <rev>` | make `<rev>` the working copy | `git checkout` |
| `jj rebase -d <dest>` | rebase (descendants auto-follow) | `git rebase` |
| `jj bookmark create <n> -r @` | name this change | `git checkout -b` |
| `jj git push --bookmark <n>` | push to remote | `git push` |
| `jj git fetch` | fetch from remote | `git fetch` |
| `jj undo` | undo last operation | `git reflog` + reset |

## Authority

Controller-owned local task completion is distinct from feature-bookmark integration and shared history. Only the controller may commit an accepted task or a separately reviewed final fix after the applicable formal-plan acceptance gate. Plan, skill, and `Commit` metadata do not authorise implementers or fixers to run VCS commands. The controller may advance the declared local feature bookmark only as that formal completion requires. That formal task permission does not authorise integration, rebasing, splitting, squashing, amending accepted commits, pushing, submitting, PR operations, shared-history operations, or any other bookmark operation. Those remain user-controlled. Raw Git remains prohibited.

## Never Do

- `git add` — no staging area
- `git commit` — use `jj describe` + `jj new`, or `jj squash`
- `jj branch` — **renamed to `jj bookmark`**; `jj branch` is stale API
