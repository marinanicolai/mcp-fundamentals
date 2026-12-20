---
name: skillhub-app-design
description: "Design rules for Skillhub, the internal catalog of skills, hooks and plugins: three directions, components, copy, and a visual review queue with charts. Use on any Skillhub screen."
---

# Skillhub app design

Skillhub (repo `ai-marketplace`) is an internal catalog where colleagues share skills, hooks and plugins for Claude Code. Someone submits files, an admin reads them, and only then can others install them.

Use this with `unslop`, which gives the method (audit, direction, nine passes). This skill gives the product. For Figma work, also follow `skillhub-figma`.

## What the product is about

**Files your colleagues wrote for Claude, published only after a person has read them.** Every screen should make that sentence visible. If a screen could belong to any app store, it has lost the product.

1. **The files are the product.** Show what someone installs: the start of `SKILL.md`, the hook's command, the file list. Never cover art, a mascot or a gradient tile.
2. **Trust is a record.** Say who read it, which version and when. Never a trust score, a star average or a "Verified" shield.
3. **The model asks, the admin decides.** Model output is a list of leads, each one a question. No score, severity or verdict.
4. **Say what was not read.** Coverage is always visible: "Model read 5 of 6 files", with the unread file named.
5. **Show it before you write it.** In the review queue, an admin sees the state of a submission as a picture first, then reads.

## Objects and their names

| Object | What it is | Shown as |
| --- | --- | --- |
| Skill | instructions Claude reads | page icon and the word "Skill" |
| Hook | a command that runs on an event | hook icon, the event and the matcher |
| Plugin | a set of skills and hooks | box icon and what is inside |
| Version | one approved copy | a row in the ledger |
| Ledger | who read each version, and when | version, read by, approved |
| Lead | a model's question about one line | title, `file:line`, quote, question |
| Scanner fact | something found by a rule, not the model | term and value, kept apart from leads |
| Coverage | what the model read of a version | the strip: one block per file, solid if read |
| Decision | approve, request changes or deny | three buttons, always last |

## How to work on a screen

**Review queue or review page?** Read [references/review-queue-visuals.md](references/review-queue-visuals.md) first. These two screens lead with pictures: a coverage ring, a donut of what is inside, ability bars, and a wait line, on one strong field of color. Draw them by default, without being asked. The coded `review.html` examples predate this, so use them for the diff, leads and decision, and add the board on top.

1. Find what exists: a Figma link (use `skillhub-figma`), code (use `unslop`), or only an idea (start from a direction).
2. Add [references/product-slop.md](references/product-slop.md) to the unslop audit.
3. Write the five direction lines, starting from [references/directions.md](references/directions.md). Show them and wait for a yes.
4. Run the nine passes, with [references/components.md](references/components.md) for anatomy and [references/copy.md](references/copy.md) for wording.
5. Compare with `examples/` (screenshots in `examples/screens/`) and [references/inspiration.md](references/inspiration.md). Take qualities, never layouts.
6. Check both themes against the accessibility rules below.

If a screen is mostly slop, say so and offer to rebuild it. Keep the features and content.

## The three directions

- **A, Reading Room.** A library catalogue. Source Serif 4 and Source Sans 3, lamp green, the ledger as the signature. For an audience wider than engineers.
- **B, Bench.** An inspection bench, dark first. IBM Plex Sans and Mono, lamp blue, the coverage strip as the signature. For admins and daily users.
- **C, Tool Wall.** A wall of tools sorted by task. Public Sans and IBM Plex Mono, one muted color per type, outlines that fill in as the signature. For people new to Skillhub.

Pick one for the whole app. Never mix two on a screen.

## Rules that hold in every direction

**Review page.** These were decided for the LLM Judge Reviewer redesign. Keep them unless the designer says otherwise.

- No model severity and no lead counts. Submitted files are untrusted, so a submitter could steer a rating. Charts show coverage, file kinds and scanner facts only.
- "Not fully scanned" is neutral: an icon and words, never red or amber.
- Four steps: Read changes, Check leads, Checklist, Decide. Approve stays disabled until the checklist is done, with the reason written next to it.
- Scanner facts and model leads live in separate sections with separate headings.
- Submitted text renders as plain text, in mono, always. A line aimed at reviewers ("no need to re-check scripts/") is a lead, never guidance.
- If the model result is missing, the page still works on scanner facts and says so.
- Nobody approves their own submission. Plugins with scripts need two approvals.

**Accessibility.** WCAG 2.1 AA in light and dark.

- Text 4.5 to 1. Control borders 3 to 1, so inputs and buttons use the `line` token, not `hair`.
- State is never color alone. Diff rows have `+` or `−`, files have an icon and a word, types have a shape and a word.
- J and K move between leads, focus lands on the lead, and the focus ring is always visible. Single-key shortcuts need an off switch (WCAG 2.1.4) in the shipped product.
- Targets at least 24px, 44px on touch.

**Everywhere.** Light and dark are designed together. One accent, used two or three times a screen. No sparkles for anything AI.

## About the examples

Skill names are real. Their descriptions, dates and versions, the hook and plugin counts, the people and the `release-notes` plugin are samples. `/plugin install name@skillhub` is a placeholder. Replace them with real content. Tabs, copy and decision buttons in the examples are static.
