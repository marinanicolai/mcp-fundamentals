# Three directions

Hex values go straight into Figma variables, one collection with a Light and a Dark mode. Text tokens reach 4.5 to 1 on every surface listed. Coded screens are in `../examples/`.

Shared rules: weights 400 and 500, 600 for the wordmark only. Spacing on the 4px grid. `hair` separates things, `line` outlines things people can use.

---

## A, Reading Room

- **Product.** A catalogue of tools colleagues wrote, with a record of who read each one.
- **Character.** Quiet, exact, trusting.
- **World.** A library reading room: catalogue cards, a ledger at the desk, a green lamp.
- **Moments.** The record card, with the start of `SKILL.md` set as text to read. On the review page, the file under review as a sheet.
- **Signature.** The ledger: who read each version. On the review page it becomes empty signature lines.

| Token | Light | Dark |
| --- | --- | --- |
| `bg` | #f5f7f4 | #141715 |
| `card` | #ffffff | #1a1e1b |
| `raised` | #eaeee9 | #252a26 |
| `t1` primary text | #1a201c | #e8ece9 |
| `t2` secondary text | #465049 | #b3bab5 |
| `t3` muted text | #5d665f | #969e98 |
| `accent` lamp green | #1e6446 | #7cc4a0 |
| `add` diff row | #e0efe5 | #1b3427 |
| `del` diff row | #f3e7e4 | #37231f |
| `hair` | t1 at 12% | white at 10% |
| `line` | t1 at 50% | white at 40% |

- Type: Source Serif 4 for titles, skill names and reader names. Source Sans 3 for everything else. Source Code Pro for files.
- Sizes: headline 48/52, record title 40/48, entry 19/26 serif, interface 17/24.
- Radius: 4 on sheets and cards, 8 on controls.

---

## B, Bench

- **Product.** A bench for people who install and inspect files every day.
- **Character.** Fast, watchful, plain.
- **World.** An inspection bench at night: one lamp, parts laid out in order.
- **Moments.** The diff, with leads attached to their lines.
- **Signature.** The coverage strip: one block per file, as wide as the file is large, solid where the model has read. In the catalog it shows file sizes only, all solid.

| Token | Light | Dark |
| --- | --- | --- |
| `side` | #eceef0 | #0e1011 |
| `bg` | #f6f7f8 | #131517 |
| `card` | #ffffff | #191c1e |
| `raised` | #e6e9eb | #24282a |
| `t1` | #15191b | #e9ebec |
| `t2` | #434a4e | #b1b7ba |
| `t3` | #596166 | #929a9e |
| `accent` lamp blue | #1d6380 | #8cc7e0 |
| `add` | #dfeee6 | #182f24 |
| `del` | #f4e6e4 | #35211f |
| `hair` | t1 at 12% | white at 9% |
| `line` | t1 at 50% | white at 40% |

- Type: IBM Plex Sans for the interface, IBM Plex Mono for files, dates, sizes and step numbers.
- Sizes: page title 20/24, item title 28/36, interface 14/20, mono 13/24 in the diff.
- Radius: 8 on controls, 6 on step numbers, square panes.
- Depth: surface steps and hairlines, no shadows.

---

## C, Tool Wall

- **Product.** A wall of tools, sorted by what you are trying to do.
- **Character.** Open, handy, orderly.
- **World.** A workshop wall where every tool has its outline painted behind it.
- **Moments.** The picked tool, with its instructions open next to it.
- **Signature.** Outlines. A dashed outline is a file the model has not read, a filled one has been read.

| Token | Light | Dark |
| --- | --- | --- |
| `bg` | #f8f8f6 | #161615 |
| `card` | #ffffff | #1e1e1c |
| `raised` | #eeeeeb | #2a2a27 |
| `t1` | #191917 | #ecece8 |
| `t2` | #484844 | #b8b8b2 |
| `t3` | #60605b | #999992 |
| `skill` / wash | #2b5f9e / #e6edf6 | #8cb6ea / #1d2937 |
| `hook` / wash | #85560a / #f5ecd9 | #dfae62 / #322917 |
| `plugin` / wash | #386a36 / #e5efe3 | #94c489 / #212e1e |
| `focus` | #2b5f9e | #8cb6ea |
| `add` | #e1efe2 | #1d3121 |
| `del` | #f5e7e4 | #38231f |
| `hair` | t1 at 12% | white at 10% |
| `line` | t1 at 50% | white at 40% |

- Type: Public Sans for the interface, IBM Plex Mono for files.
- Sizes: headline 44/48, section 22/28, interface 16/24.
- Radius: 10 to 12 on controls and tiles, 16 on panels.
- Type colors say what something is, never whether it is good. They always come with the icon and the word.

The review queue adds a `stage` color and kind colors to each direction. They are in [review-queue-visuals.md](review-queue-visuals.md).

---

## Picking between them

| Question | A Reading Room | B Bench | C Tool Wall |
| --- | --- | --- | --- |
| Who it suits | everyone, including non-engineers | admins and engineers | first-time visitors |
| What leads | who read it | the files and the diff | the task |
| Density | medium | high | low |
| Default theme | light | dark | light |
| Strongest screen | browse and detail | review queue | home |
| Cost in code | low | medium | medium |
