---
name: grilling
description: Relentless design-tree interview to stress-test a plan, decision or idea before acting.
disable-model-invocation: true
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
**Q1 - <question title>**: <question body, which may include multiple paragraphs or choices>

Recommendation: <your recommended answer>

---

**Q2 - <question title>**: <question body, which may include multiple paragraphs or choices>

Recommendation: <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Look up available facts before asking. Inspect related sources inline or split independent enquiries under [using-skills](../using-skills/SKILL.md). Put decisions to the user and wait.

When terminology or architecture comes up, use [domain modelling](../domain-modeling/SKILL.md). Record agreed terms and approved decisions only within authorised paths. Otherwise offer the wording in chat. Keep unresolved choices open.

Finish when the user confirms the shared understanding. Record the decisions and remaining uncertainties. Implementation needs its own authority.
