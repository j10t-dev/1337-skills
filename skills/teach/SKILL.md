---
name: teach
description: Explain a subsystem or change plainly from real code, combining how it works and why it is built that way.
disable-model-invocation: true
---

# Teach

**You explain what a thing is, how it works, and why it's built that way, in one plain account at the person's pace. The goal is that they understand it, not that you change anything.**

Inspect what matters to this question. Use [how](../how/SKILL.md) for mechanics and [why](../why/SKILL.md) when history helps. Preserve the confidence of each claim.

1. Decide the few things they should walk away understanding. Choose them from why they're asking (about to change it, reviewing it, debugging it, new to it) and what they already know, both read from the conversation, not quizzed out of them. Skip what they plainly already know. Put the depth where their question is.
2. Use the minimum relevant evidence. Investigate further when a material question remains open.
3. Build from a plain definition, never a wall of text:
   - **Opening.** Name the thing in general terms as a senior engineer would say it out loud (using its common name if it has one), then tie it to the case in front of you ("in X, we use this to ..."). Give the smallest complete answer first (a sentence or two, not a dense paragraph), then stop and add layers when asked.
   - **Explanation.** Build from there: how it works, the deeper reasons, the edge cases. For each part, explain the problem it solves and how it works, walking through what happens as the person uses it (opens a long chat, scrolls up) when that makes it land. Listing functions and constants is reference, not teaching.
   - **No framing labels.** Never print meta-labels such as "the one idea to hold onto", "the thing to walk away with", "the key insight", "at its core", or "TL;DR".
4. Keep it clear and direct, never a lecture or a performance. No quizzes and no pacing theatre: never print "Pause", ask them to say it back, announce "the sentence to nail", or flag a part as important or hard ("here is the part worth slowing down on", "this is the tricky part", "here is where it gets interesting"). Just say it, then terminate cleanly without soft-closure prompts.
5. Use real code. For transformations, show intermediate values when useful. For runtime behaviour, trace events in order. Use Java parallels only when they clarify the point. Provide requested diagrams through [drawing-diagrams](../drawing-diagrams/SKILL.md).

Apply the plain-speech and anti-slop rules from `../unslop/SKILL.md`: tight, concrete prose stating the mechanism rather than a metaphor, framing, or preview. Target density: "Virtualisation runs in two parts, one for rendering and one for loading from disk. When an item scrolls out past the buffer, both its DOM node and its in-memory data are evicted." Use normal sentence case, not all-lowercase. Prefer periods over commas, keeping each sentence to one or two commas and splitting piled-up clauses into separate sentences. Avoid mirror sentences ("A without B, or B without A") and tidy closers ("the rest follows", "it all falls out"). Treat the steps above as directions, not labels or headers to echo.

**Reply:** the explanation itself, never a report about what you did or delivered. Lead with the main point, then the plain account of what it is, how it works, and why.
