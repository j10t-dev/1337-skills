# Evaluating

These skills are on trial. Each link opens the installed skill. Use the command shown with your installation's usual prefix. The model can also select `blood`, `domain-modeling`, `prototype` and `show-me-your-work` automatically.

| Try it when… | Skill | Source |
|---|---|---|
| You want to trace a request through unfamiliar code | [`/how`](../skills/how/SKILL.md) | [PStack] |
| You want the evidence behind a design decision | [`/why`](../skills/why/SKILL.md) | [PStack] |
| You want a worked explanation of a change using real values | [`/teach`](../skills/teach/SKILL.md) | [PStack] |
| You want to practise a topic one question at a time | [`/socratic-tutor <topic>`](../skills/socratic-tutor/SKILL.md) | [Jane Street] |
| A session went off track and you want to learn from it | [`/reflect`](../skills/reflect/SKILL.md) | [PStack] |
| You keep correcting the same mistake across sessions | [`/correct`](../skills/correct/SKILL.md) | [PStack] |
| You want to measure a visual reference before building from it | [`/extract-taste`](../skills/extract-taste/SKILL.md) | [Julien Thibeaut] |
| You want to try a state model or compare interface variants | [`/prototype`](../skills/prototype/SKILL.md) | [Matt Pocock], revision unrecorded |
| You need to agree project terminology or record an architectural decision | [`/domain-modeling`](../skills/domain-modeling/SKILL.md) | [Matt Pocock], revision unrecorded |
| You want a rendered Mermaid diagram | [`/drawing-diagrams`](../skills/drawing-diagrams/SKILL.md) | Local |
| You want to check a state machine and see the shortest path to a failure | [`/statechart`](../skills/statechart/SKILL.md) | [PStack statechart] |
| You want a decision trail for a plan, unattended work or a handoff | [`/show-me-your-work`](../skills/show-me-your-work/SKILL.md) | [PStack] |
| You want to write, test or debug Blood code | [`/blood`](../skills/blood/SKILL.md) | [Anomaly] |
| A project needs its first end-to-end verification guide and feature map | [`/create-verification-skill`](../skills/create-verification-skill/SKILL.md) | [PStack] |

## Maintenance

This table defines which skill directories to exclude from routine maintenance. Keep the files under `skills/<name>/` so one-level loaders can discover them. Follow the [repository rules](../AGENTS.md) for imports and targeted changes. Check the [existing local changes](../README.md#intentional-divergences-from-upstream) before updating from source.

Before promotion, check dependencies. For example, `statechart` uses the renderer in `drawing-diagrams`. Promote the renderer first or make the chart independent of it. Move the approved entry to [Core](../README.md#core), update the automatic selection list above and keep the source and revision in the upstream notes. Files, names and invocation settings stay in place.

[Anomaly]: https://github.com/anomalyco/blood/tree/0d07ddcf89721ce27cff19f8a346029fc0f28937/skills/blood
[PStack]: https://github.com/cursor/plugins/tree/fd268b808c786469e6dd8c8d9db864d0de4d669e/pstack/skills
[PStack statechart]: https://github.com/cursor/plugins/tree/519d36aa98955bf680db01bcde5fdfba686dc901/pstack/skills/statechart
[Jane Street]: https://github.com/janestreet/agent_skills/tree/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor
[Julien Thibeaut]: https://github.com/ibelick/skills/tree/354dab8ac275c87e2096dd9ffe664126857b1c0b/skills/extract-taste
[Matt Pocock]: https://github.com/mattpocock/skills
