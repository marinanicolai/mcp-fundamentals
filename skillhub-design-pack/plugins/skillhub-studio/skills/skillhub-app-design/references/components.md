# Components

The review queue's charts are in [review-queue-visuals.md](review-queue-visuals.md).

Anatomy that holds in all three directions. Each one is coded in `../examples/`.

## Catalog item

- Name exactly as it is installed, one line on what it does, the date it was last approved.
- The type as icon and word when types are mixed.
- A row with a hairline, not a card. At least 40 tall.
- No install counts, stars or "popular" tags unless the data is real and helps someone choose.

## Detail

Order: type, name, what it does, install command with Copy, the start of `SKILL.md` (or the hook's command), the ledger. Reviews and How to use come after.

## Ledger

- Version, read by, approved. Newest first, one line each.
- Two readers on one version are two names on the same line.
- In users' view, show approved versions only. A rejected submission is not a version.

## File list

- Icon for read, partly read or not read, then the file name, then "modified" or "added". A legend under the list.
- A coverage line above: "Model read 5 of 6 files, 18.2 of 24.0 KB".
- The unread file is named again in the viewer footer.

## Coverage strip

- One block per file, width by file size, 3px gap, 12 tall. Solid for read, outline for not read.
- It is a picture of the coverage line, so the line is always there too.

## Diff viewer

- Tabs: Changes since the last approved version, As installed, All files, Hook commands.
- Header: path, "4 added, 2 removed", Previous (K) and Next lead (J).
- Rows: old line, new line, `+` or `−`, text. Removed text is also struck through.
- Screen readers hear "Added" or "Removed" on each row.
- Footer: what the model read in this file, and what it did not read elsewhere.

## Lead

- Title in plain words, `file:line`, the quoted text in mono, one question.
- Actions: Jump to line, Use quote in request, Looked at.
- Attached under its line in the diff, with a 3px rail in the accent. In the side column, flat with a hairline.
- "Looked at" is saved per reviewer and per version.

## Steps

Read changes, Check leads, Checklist, Decide. The current step is filled, the others are outlined. A finished step gets a check mark and the word "Done" for screen readers.

## What decides

The approval rules as a short list with met or not met. Approvals are signature lines: "First reader", "Second reader", each with a name or "Not signed yet".

## Decision

Request changes, Deny, Approve. Approve uses `aria-disabled` rather than `disabled` while it waits, so keyboard users can reach it and hear why.

## Hook submission form

- Ask for the event, the matcher and the command in separate fields, and build the JSON from them. Show the JSON below, read only, with "Edit as JSON" for people who want it.
- On invalid JSON, name the line and what is wrong: "Line 6: missing comma after the matcher". Never only "Invalid JSON".

## Empty and failed states

- Empty queue: "Nothing waiting" and the last thing reviewed.
- No model result: "The model has not read this version. Scanner facts are below", with Run again.
- No search match: the words they searched, and a link to submit a skill.

## Mobile

- Browse works fully. Review works, with the files and diff first and the decision last.
- The diff scrolls sideways inside its own box. The page never does.
