---
name: deeper-task
description: "Deepen a task: say what a top professional would do, start from and check against, then rewrite the prompt to ask for exactly that."
disable-model-invocation: true
---

# Deeper task

## Task

The task is whatever the user gave with the invocation. If they gave none, use the task currently in progress in the conversation. If neither exists, ask "Which task should I deepen?" and wait for the answer.

## Prompt

Treat the task as if the user had sent this:

> I want a deeper version of this task, not a bigger one. Before rewriting it: (1) say what a top professional in this field would do here that I'm not asking for; (2) name the rawest material they would start from instead of what has already been digested for me; (3) name the specific methods and tools they would use; (4) say what, other than you or me, would show the result is right. Then rewrite my prompt to ask for exactly that.

## Answering

- Name the field and the professional first, specifically enough that their methods follow from it.
- Make each of the four answers concrete for this task: named sources, datasets, methods, tools and checks, never categories of them.
- For (4), name an independent check: a measurement, an external dataset, a domain expert, a test the result can fail, or real-world behaviour.
- Keep scope fixed. Depth means better inputs, methods and checks for the same goal, never extra deliverables.
- End with the rewritten prompt in a fenced block, ready to paste or run. Then stop and wait; the user decides whether to run it.
