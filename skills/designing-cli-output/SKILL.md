---
name: designing-cli-output
description: Use when writing, changing or reviewing anything a CLI command prints, including listings, status lines, errors, empty states, help and piped output
---

# Designing CLI output

The target is _dense_, _quiet_ output that is easy to _scan_. One record is one line. Weight, indentation and space build hierarchy. Colour adds emphasis but never carries meaning on its own. The precedents are gh with its Primer CLI guidelines, jj, ripgrep, uv, Cargo, Taskwarrior, kubectl, duf and Lip Gloss.

Done means every line the command prints is accounted for: it follows each rule below, or the deviation is named with its reason.

The target look, with colour as a terminal renders it. Open the images when you need to see weight, dimming and alignment rather than read about them.

![Grouped listing with shortest-prefix IDs, dim metadata and a footer](assets/listing.png)

![Status line, outcome list and summary, ambiguous-ID error, warning and hints](assets/outcomes.png)

## Layout

- One line per record, with no blank line between records. A blank line separates groups and nothing else.
- Print a group name once as a heading, then indent its records two spaces. The heading is the name in bold, followed by dim metadata joined with ` · `, as in `inbox · 12 open · 3 closed`.
- Short fixed-width fields come first and free text comes last. Cut free text at the terminal width with `…`. Full text belongs in piped output or a detail view.
- Render tables as aligned columns under a dim header row. Hierarchy comes from weight and space alone, so content, errors, help and summaries are printed without borders, boxes, panels or rules.
- Print only what carries information. Hide a column that is empty or zero on every row. Hoist a value that is identical on every row into the heading or footer. Skip empty groups.
- Collapse repeated empty states into one line that names the members: `4 projects have no tests: alpha, beta, gamma, delta`.
- End with one dim footer line for anything hidden or totalled: `12 hidden: 9 archived, 3 drafts`.
- Use `-` as the one placeholder for a missing value. When the reason a value is missing matters, write the reason as a word, such as `never` or `not deployable`.
- Show times as short relative values on a terminal (`8d ago`) and as exact ISO 8601 when piped.

```stdout
inbox · 3 open · 1 closed
  k3vq_8xtm  reply to the landlord about the boiler service
  m7rd_2pzl  renew passport before the summer
  p9wh_4cjn  compare broadband offers and cancel the old contract before it auto-renews in…

shopping · 2 open
  a2fs_9kdu  coffee beans
  b8ty_1mqe  bin bags
```

## IDs

- Display IDs at a fixed width. Bold the shortest unique prefix and dim the rest, as jj does. Every command accepts any unique prefix as input.
- Compute uniqueness against every ID the command would accept as input, not just the rows on screen. A prefix taken from filtered output must still resolve to exactly one record.
- A prefix that matches several records is an error that lists the candidates.
- Colourless output shows the full ID. The prefix is a typing aid; stored and piped identifiers are always full.

## Wording

- Status lines start with a verb. Use the past tense once work is done and the present participle while it runs: `Pulled 45 items in 1.2s`, `Archiving 3 items`. Make the count bold and the timing dim.
- A noun after a count is always plural, as in jj: `1 items`, `6 vulnerabilities`, `Pulled 1 items in 0.4s`. A noun with no number attached takes the singular. Counts are written out in full, never `item(s)`.
- One line is one fragment, with no full stop. Separate fields with aligned columns or ` · `.
- An empty state is one line that names its scope: `No open items in shopping`.
- Change lines lead with a symbol, as uv does: `+` added, `-` removed, `~` changed.
- Errors take the form `error: <what failed>`, followed by `hint: <exact command to run>` when a fix exists. Lead with the consequence, then the remedy. `warning:` and `hint:` take the same form, with lower-case labels followed by a colon.
- Collapse repeated errors of one kind under a single line with a count.
- Show an outcome as a symbol plus a lower-case word in a fixed-width column, following Primer: `✓ passed`, `✗ failed`, `! blocked`, `○ skipped`, `○ unchanged`. A finding that needs attention takes `!` before its kind, as in `! vuln`. The word carries the meaning, so the line reads correctly without colour. Summaries repeat the bare words: `1 passed · 1 failed · 1 blocked`.

```stderr
error: "k3" matches 2 items
  k3vq_8xtm  reply to the landlord about the boiler service
  k3zb_5wnr  book the car in for its MOT
hint: type more of the ID
```

## Terminal versus pipe

- When stdout is not a terminal, print one record per line with tab-separated fields and the group as the first field. Print plain text: no header, no truncation, no colour and no ANSI codes, with exact timestamps. `grep` returns whole records.
- Results go to stdout. Status, progress, warnings, hints and errors go to stderr.
- Colour is on only when the output is a TTY, `NO_COLOR` is unset, and `TERM` is set to something other than `dumb`.
- Draw progress only on a stderr TTY, after a short delay, and erase it on completion. Cargo waits 500 ms.

## Colour

- Colour follows meaning. Bold marks the primary token: heading name, ID prefix, count. Dim marks secondary text: ID rest, metadata, timings, empty states, footers.
- Use state colours only alongside a word or symbol: red `failed`, yellow `blocked` and `warning`, green `passed`. Stay within the 8 basic ANSI colours.
- Escape data before it reaches a markup renderer. Rich, for one, treats `[lowercase…]` as a style tag and swallows it.
