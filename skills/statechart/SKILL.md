---
name: statechart
description: "Model-check a TLA+ state machine with TLC and render it as a Mermaid statechart with shortest bug paths."
disable-model-invocation: true
---

# Statechart

The chart shows how a system moves between states, in the words of the person who reads it. That person, the reader, decides whether the behaviour is right.

## Run

Work in a scratch folder outside the repo. Write a TLA+ spec and its config. Then run:

```sh
sh <skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

The wrapper runs `scripts/statechart.ts` using a runtime that executes TypeScript.

The first run downloads the latest stable `tla2tools.jar` into `$XDG_CACHE_HOME/1337-skills/tla2tools/`, which defaults to `~/.cache`, and needs the network, `curl` and `jq`. TLC runs on the system `java`, Java 11 or later. Set `TLA2TOOLS` to use another jar.

## Write the spec

- Write each rule that the reader agrees to as an INVARIANT. A rule can be about a screen, a result, a stored value, or a message. If the model has no variable for a rule, add the variable. Never weaken a rule to make it hold.
- Write `Next` as a disjunction of the actions, such as `YouPressPlay \/ YouPressStop`. If you do not, TLC names every step `Next`.
- A state with no step out breaks `NoDeadlock`, also when it is a correct end state. When an INVARIANT or a PROPERTY already has that name, the rule is `CHECK_DEADLOCK`. Add to `Next` an action that is true only in the end states and changes nothing, such as `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`, and give it a label in `step()`.

## Pick the chart

You do the work that needs judgement: the words on each state and arrow, the phases and their colours, the title, and the report to the reader. Put your work in a view module, and give it with `--view`.

To show the reader's words, the view exports `state(vars)`. The value that `state()` returns picks the form:

- A string gives a flat chart: `export const state = (v) => (v.paid ? "Paid" : "Paying");`
- An array gives parent states: `export const state = (v) => v.main.split(".");`
- An object gives one parallel region for each key: `export const state = (v) => ({ Playback: v.playback, Volume: v.volume });`

Label each state with what the reader can see or cares about, such as "Paying" or "Lease held, write pending". Keep variable names out of labels. In `vars`, a TLA+ sequence is an object with keys from 1, so `v.pc[1]` is `pc[1]`. A set is an array.

The view can also export `step(action, from, to)`. It gets the TLC action name and the values before and after the step, and it returns the label of the arrow. Write each step label as the user sees it happen, such as "you press play" or "the connect fails". Do not name the code or the TLA+ action. Two actions that end the same in the chart get the same label, so that they share one arrow.

When a step can occur only in some conditions, end its label with the condition in brackets, in the reader's words, such as `you press play [while the file loads]`. In a regions chart, the command writes the condition on the other regions on the arrow, in the words of their labels, such as `[when Offline]`. Your brackets replace it, and two arrows from one state can then look the same. So in a regions chart, do not write brackets for a condition on another region. When a value that no label shows decides where a step goes, name the result in the label, such as "the roster read fails".

The view can also export these:

- `group(vars)` returns the name of a phase. Each chart state gets the colour of its group. When the model states behind one chart state are in different groups, that state gets no colour.
- `colors` gives each group name a colour class.
- `title` is a string that the chart shows at the top.

The command calls `state()` and `group()` at most once for each model state, and `step()` at most once for each step. The chart and the report both use those answers. So make each function depend only on its arguments.

The chart does not draw a step that stays in one label. Split a label when the reader must see such a step.

Aim for about 20 arrows or fewer, because a busier chart is hard to read. First return coarser labels from `state()`. Give one label to values that act the same, and leave out a detail that the reader does not need, such as a call in flight whose return changes nothing. Keep each state of a bug path, and keep each mark. When a merge changes a `breaks` state to `mayBreak`, it hides where a rule breaks. Do not merge two states that break different rules, because the reader then cannot see which rule breaks where. If the chart is still too busy, return `null` from `step()` for the steps that the reader does not need, such as a reset that every state has, or a step whose arrow repeats what other arrows show. Obey these rules when you hide steps:

- Keep each chart state reachable by arrows from a start state.
- Keep at least one arrow out of each chart state that has a step out in the model.
- Hide all the steps of an arrow, or none of them. When you hide only some, its condition gets narrower.
- In the hand-off, say which steps the chart hides.

## Read the report

- **Marks and legend.** A state breaking a rule gets class `breaks`; when only some underlying model states break it, the class is `mayBreak`. The legend names each mark's rules; if two rules share one mark, state in the hand-off which state breaks which rule. In a regions chart, a state gets marked when every region combination including it can break a rule, or when a breaking combination has no individually marked state (marking all states in that combination).
- **States after a bug.** TLC explores past a rule-breaking state, so the chart includes states after a bug.
- **Bounding state space.** Because TLC continues past bugs, an unbounded model can run indefinitely; keep constants small or add a `CONSTRAINT`.
- **`VIEW` and `SYMMETRY`.** TLC collapses equivalent states into one; an arrow can lead to that collapsed state rather than the step's direct target, and the report notes this.
- **`CONSTRAINT` and `ACTION_CONSTRAINT`.** TLC checks rules in states past a `CONSTRAINT` or `ACTION_CONSTRAINT` without exploring them or checking them for deadlock. When the shortest bug path ends in such a state, the chart draws it and the report gives the path, while omitting other states past the bound (deadlocks there do not show). TLC also checks rules after steps excluded by `ACTION_CONSTRAINT` (even when reached another way), drawing such a step when it ends a shortest bug path.
- **Multi-rule runs and the 100,000-state bound.** The command runs TLC on the config as written with one worker, removing each broken rule and re-running until none break. After the first break, each run caps at 100,000 distinct states. If a run hits that bound or errors, unchecked rules appear under "Rules not checked" (unmarked in the chart, able to hold or break); remove broken rules from the config or shrink the model to check them. The bound adds a module that changes TLC's variable order, which can yield a different property counterexample than an unbounded run.
- **`tlc.out` and warnings.** `tlc.out` holds TLC's output on the config as written; when the chart omits a broken rule's bug path, `tlc-RULE.out` holds that run's output. When TLC repeats its first warning, plain TLC prints it twice, while `tlc.out` shows it once because TLC omits the second copy from the output this command reads. That happens only when Java runs with `-XX:+UseParallelGC`; otherwise TLC's first warning is its advice to pass that flag, which it prints once.

## Show the chart

Render `chart.mmd` with the `drawing-diagrams` skill: run `sh <skill dir>/../drawing-diagrams/scripts/render chart.mmd --css <skill dir>/references/marks.css`, then show the user the SVG and the Mermaid text as that skill says. The chart has a budget of 500 states, counted by TLC on the config as written. Above that, the chart draws only the paths to the rules that break, and when no rule breaks, the command writes no `chart.mmd`. It still checks each rule, and the report gives the state count and each bug path. To see the whole graph, make the model smaller.

`references/marks.css` colours each group class, the `breaks` and `mayBreak` marks, `bugPath` on each state of the shortest path to a bug, and `repeats` on each state that a PROPERTY counterexample repeats forever. Use another renderer only when the user asks for it.

## Hand off

Give each chart and its Mermaid text to the person who must decide. Add one line for each bug: the rule, the reader's sentence for that rule, and the path as the report numbers it. Say what the model leaves out. Give the command that makes the files again, with a new `--out` folder.

When the model describes code, replay each bug path against the real code, as a test or a live repro, one step for each action. If a bug does not occur, think that the model is wrong until you show that it is not.
