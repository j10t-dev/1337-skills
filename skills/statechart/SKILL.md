---
name: statechart
description: "Model-check a TLA+ state machine with TLC and render it as a Mermaid statechart with shortest bug paths."
disable-model-invocation: true
---

# Statechart

The chart shows how a system moves between states, in the words of the person who reads it. That person, the reader, decides whether the behaviour is right.

## Run

In an authorised scratch directory, write the [spec](#write-the-spec) and its config (`SPEC.cfg` by default). Supply a [view](#pick-the-chart) for reader-facing labels. Run from that directory.

```sh
sh <skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

Use a new or empty output directory (default `SPEC-chart`). Only exits 0 and 1 write results.

| Exit | Meaning |
|---|---|
| 0 | All rules hold in the checked model. |
| 1 | A rule breaks. Check for additional unchecked rules in the report. |
| 2 | The command or check failed. Diagnose the reported error before drawing conclusions. |
| 130 or 143 | Interrupted by SIGINT or SIGTERM. |

Read `report.md` and `tlc.out`. The command also writes `tlc-RULE.out` for each broken property and each broken rule off the chart. Up to and including 500 states, show `chart.mmd`. Above 500, only failing paths are drawn. If all rules hold above 500, hand off the report and state count without a chart.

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

Trace each shortest bug path. A `breaks` mark identifies a broken rule, while `mayBreak` means only some underlying states break it. Name the rule for each state when a mark covers several rules. Report unchecked rules separately and leave their outcome open.

For multi-rule runs, warnings, constraints, continued exploration after failure, state collapse or the 100,000-state follow-up limit, read [TLC interpretation](references/tlc.md) before reporting.

## Show the chart

When a chart exists, run `sh <skill dir>/../drawing-diagrams/scripts/render chart.mmd --css <skill dir>/references/marks.css` from the output directory. Follow [drawing diagrams](../drawing-diagrams/SKILL.md) for rendering and show both the SVG and Mermaid text.

`references/marks.css` colours each group class, the `breaks` and `mayBreak` marks, `bugPath` on each state of the shortest path to a bug, and `repeats` on each state that a PROPERTY counterexample repeats forever. Use another renderer only when the user asks for it.

## Hand off

Give each chart and its Mermaid text to the person who must decide. Add one line for each bug: the rule, the reader's sentence for that rule, and the path as the report numbers it. Say what the model leaves out. Give the command that makes the files again, with a new `--out` folder.

When the model describes code, replay each bug path against the real code, as a test or a live repro, one step for each action. If a bug does not occur, think that the model is wrong until you show that it is not.
