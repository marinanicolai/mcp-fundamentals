# Review queue visuals

Read this for any work on the review queue or the review page. The goal: **an admin sees the state of a submission before reading a word of it.** Text then confirms what the picture said.

Look at `inspiration/review-queue-visual.jpg` first. Take four things from it: one saturated field of color, white cards on top of it, one clear picture per card, big shapes with few words. Leave the rest: its overlapping cards hide content, its serif titles and calendar icons mean nothing here, and its blank bars must become real data.

## Two screens

**Queue** (`/admin/queue`): which one do I open next?
**Review** (`/admin/queue/:id/review`): what am I dealing with in this one?

### Queue, top to bottom

1. **Title line.** "7 waiting, oldest 3 days".
2. **Wait line**, full width, about 200 tall. One horizontal axis from "Today" to the oldest day. Each submission is a 40px tile with its type icon, placed by how long it has waited. Claimed ones carry the reader's initials. This is the main picture.
3. **Submission rows**, 88 tall. Left to right: type tile 48px, name and submitter, coverage ring 56px, kind bar 160px wide, abilities as icons with words, four-step progress, claim. The whole row opens the review.

### Review: the board

A band across the top of the review page, above files, diff and leads. One color field (`stage`), radius 16, padding 24, gap 16, with four cards of padding 20 and radius 12. The first card is the widest:

| Card | Picture | Columns of 12 |
| --- | --- | --- |
| Read by the model | coverage ring, 144px | 4 |
| What's inside | donut, 120px | 3 |
| What it can do | three bars | 3 |
| Review so far | four steps, filled as done | 2 |

Under 1100px wide: two by two. On a phone: one column, ring first, each card at most 220 tall.
The board collapses to a 56px strip (ring, kind bar, steps) once the admin scrolls into the diff.

The detailed files, diff, leads and decision stay below it, exactly as in components.md.

## The four pictures

| Picture | Shows | From | If the data is missing |
| --- | --- | --- | --- |
| **Coverage ring** | share of the files, by size, that the model read. "76%" in the middle, "18.2 of 24.0 KB" under it, the unread file named | model read log | empty dashed ring, "The model has not read this yet" |
| **Kind donut** | size by kind: Instructions, Hooks, Scripts, Other. Total size in the middle | file list | not drawn under two kinds. Write "All instructions, 7.1 KB" |
| **Ability bars** | three rows: Runs on its own, Runs commands, Uses the network. Each bar is files that do it, out of all files, with "1 of 6" at the end | scanner, never the model | "Not scanned yet" |
| **Steps** | Read changes, Check leads, Checklist, Decide | the admin's progress | all outlined |

Name any of these the API does not supply yet, and ask before inventing a value.

### What a picture may never say

The reference shows a health score and red severity pills. Skillhub's version must not, because submitted files are untrusted and could steer a model's rating.

- The ring is **coverage, not quality**. Label it "Read by the model" every time. Never "score", "health", "risk" or "safe".
- No grade, no letter, no severity color, no count of leads.
- 100% coverage looks the same as 60%: same color, no check mark, no celebration.
- Ability bars are facts. A long bar is not worse than a short one, so all three share one color.
- Only scanner facts and file sizes are counted.

## Color

Only the board is saturated. The page around it stays neutral.

| Token | A light / dark | B light / dark | C light / dark |
| --- | --- | --- | --- |
| `stage` | #1e6446 / #16402f | #1d5a86 / #143d55 | #2446b8 / #1c3272 |
| ring and bars | `accent` | `accent` | `focus` |
| track | `raised` | `raised` | `raised` |

Cards use `card` in both themes. Kind colors, the same in all three directions and in this fixed order:

| Kind | Light | Dark |
| --- | --- | --- |
| Instructions | #2a78d6 | #3987e5 |
| Hooks | #eb6834 | #d95926 |
| Scripts | #0f9d6c | #199e70 |
| Other | `t3` | `t3` |

They tell kinds apart for color-blind readers in both themes. In direction C these three replace the skill, hook and plugin colors inside the donut only. A kind keeps its color even when others are missing. Never red for scripts: it would read as a verdict.

## Drawing them

In code, plain SVG, no chart library. Both use a 120 box, `r="50"`, and `pathLength="100"` so lengths are percentages.

```html
<!-- Coverage ring, 76% -->
<figure>
  <figcaption>Read by the model</figcaption>
  <svg viewBox="0 0 120 120" width="144" role="img" aria-label="The model read 76 percent: 18.2 of 24.0 KB">
    <circle cx="60" cy="60" r="50" fill="none" stroke="var(--raised)" stroke-width="12"/>
    <circle cx="60" cy="60" r="50" fill="none" stroke="var(--accent)" stroke-width="12" stroke-linecap="round"
            pathLength="100" stroke-dasharray="76 100" transform="rotate(-90 60 60)"/>
    <text x="60" y="60" text-anchor="middle" dominant-baseline="central" font-size="26" font-weight="500" fill="var(--t1)">76%</text>
  </svg>
  <p>18.2 of 24.0 KB. Not read: history.md</p>
</figure>

<!-- Kind donut: one circle per kind. dasharray = share minus a 1 gap, dashoffset = minus the sum so far -->
<svg viewBox="0 0 120 120" width="120" role="img" aria-label="Instructions 65 percent, hooks 4, scripts 7, other 24">
  <g fill="none" stroke-width="20" transform="rotate(-90 60 60)">
    <circle cx="60" cy="60" r="50" stroke="var(--kind-instructions)" pathLength="100" stroke-dasharray="64 100"/>
    <circle cx="60" cy="60" r="50" stroke="var(--kind-hooks)" pathLength="100" stroke-dasharray="3 100" stroke-dashoffset="-65"/>
    <circle cx="60" cy="60" r="50" stroke="var(--kind-scripts)" pathLength="100" stroke-dasharray="6 100" stroke-dashoffset="-69"/>
    <circle cx="60" cy="60" r="50" stroke="var(--t3)" pathLength="100" stroke-dasharray="23 100" stroke-dashoffset="-76"/>
  </g>
</svg>
```

Next to the donut, a legend with swatch, kind and size: `Instructions 15.7 KB`. Numbers are text, never colored. Hovering or focusing a segment or its legend row names its files.

In Figma: ellipses with the Arc tool, one component per picture (`Visual/Coverage ring`, `Visual/Kind donut`, `Visual/Ability bars`, `Visual/Steps`, `Visual/Wait line`), values as component properties, colors from variables so light and dark switch together.

## Accessibility

- Every picture has a text equivalent on the screen, not only in `aria-label`.
- Pictures are not the only route: the wait line has the rows, the donut has the legend.
- The ring may fill once on load, 400ms. Not at all under `prefers-reduced-motion`.
- Wait-line tiles are links in waiting order, named "release-notes, plugin, waiting 2 hours". Tiles on the same spot stack upward.

## Where this wins over other rules

`unslop` says stat cards hold numbers only, and to avoid extra charts. On the review queue these pictures are the content, so this file wins. Still hold to it elsewhere: five pictures, no sparklines, no sixth card.

## Check before showing it

- [ ] Cover the text. Can you still tell how much was read, what kinds of files are inside, and what step you are on?
- [ ] One saturated field, and it is the board
- [ ] Nothing reads as a score or a verdict
- [ ] Each picture has its data, or its missing state
- [ ] The admin reaches the diff without hunting: it starts on the first screen at 1440 by 900
- [ ] Light and dark both drawn
