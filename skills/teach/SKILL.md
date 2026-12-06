---
name: teach
description: Explain a subsystem or change plainly from real code, combining how it works and why it is built that way.
disable-model-invocation: true
---

# Teach

**You explain what a thing is, how it works, and why it's built that way, in one plain account at the person's pace. The goal is that they understand it, not that you change anything.**

Teach sits on top of `how` and `why`. Get your bearings on what the work is and what it touches, then read `../how/SKILL.md` and `../why/SKILL.md` and run their passes to gather how it works and why it is that way. Blend what they find into one plain explanation, lead with what matters to the person, and go deeper when they ask. Reword freely for teaching, with one exception. Keep `why`'s confidence language intact (its hedges are findings, not style).

1. Decide the few things they should walk away understanding. Choose them from why they're asking (about to change it, reviewing it, debugging it, new to it) and what they already know, both read from the conversation, not quizzed out of them. Skip what they plainly already know. Put the depth where their question is.
2. Let `how` and `why` do the work, don't redo it. Read the code yourself to get oriented, then run the `how` and `why` passes in parallel and combine the results. Match the size to the question. Run both for a subsystem, maybe one is enough for a small change. Keep `why` scoped to the question and relevant project evidence. Widen it when the initial evidence leaves a material part of the reason unresolved.
3. Build from a plain definition, never a wall of text:
   - **Opening.** Name the thing in general terms as a senior engineer would say it out loud (using its common name if it has one), then tie it to the case in front of you ("in X, we use this to ..."). Give the smallest complete answer first (a sentence or two, not a dense paragraph), then stop and add layers when asked.
   - **Explanation.** Build from there: how it works, the deeper reasons, the edge cases. For each part, explain the problem it solves and how it works, walking through what happens as the person uses it (opens a long chat, scrolls up) when that makes it land. Listing functions and constants is reference, not teaching.
   - **No framing labels.** Never print meta-labels such as "the one idea to hold onto", "the thing to walk away with", "the key insight", "at its core", or "TL;DR".
4. Keep it clear and direct, never a lecture or a performance. No quizzes and no pacing theatre: never print "Pause", ask them to say it back, announce "the sentence to nail", or flag a part as important or hard ("here is the part worth slowing down on", "this is the tricky part", "here is where it gets interesting"). Just say it, then terminate cleanly without soft-closure prompts.
5. Teach from the real code in the repository and never leave it. For a sequence of transformations, repeat the code with a `// so far:` comment after each line stating the resulting type or state, then a table with one numbered row per line: what it is, its Java analogue, where it is used. For runtime behaviour, write the numbered log the program would print if it narrated itself. Java (Spring, Optional, final) is the analogy vocabulary. Draw a Mermaid SVG through `../drawing-diagrams/SKILL.md`, or write a standalone HTML page, only when the person asks for one.

Apply the plain-speech and anti-slop rules from `../unslop/SKILL.md`: tight, concrete prose stating the mechanism rather than a metaphor, framing, or preview. Target density: "Virtualisation runs in two parts, one for rendering and one for loading from disk. When an item scrolls out past the buffer, both its DOM node and its in-memory data are evicted." Use normal sentence case, not all-lowercase. Prefer periods over commas, keeping each sentence to one or two commas and splitting piled-up clauses into separate sentences. Avoid mirror sentences ("A without B, or B without A") and tidy closers ("the rest follows", "it all falls out"). Treat the steps above as directions, not labels or headers to echo.

**Reply:** the explanation itself, never a report about what you did or delivered. Lead with the main point, then the plain account of what it is, how it works, and why.
