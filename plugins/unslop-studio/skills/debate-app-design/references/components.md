# Components

Anatomy and rules for the components this product needs, independent of direction. Sizes follow the unslop 4px grid. The examples in `../examples/` show each one in all three directions.

## Release item (feed)

- Time in the market's time zone, issuer, release type, all on one meta line. Time first so the list reads as a timeline.
- Headline: the question the debate is about, in the voices' terms ("A £1.5bn buyback, announced the quarter office losses tripled"), not the release's own title. The original title stays on the release screen.
- A mini stance rule (about 112px wide on mobile) with one dot per voice, plus a short reading like "Split 2 to 2" or "3 of 4 say it overpays".
- State: live round in the accent ("Round 2"), not started ("Debate opens at 09:00") in muted text, finished with no marker.
- Row padding 20 on mobile, one hairline between items. No cards with shadows for a list.

## Release document

- Header line: channel, date and time, ticker and exchange, in muted small text.
- Original title and subtitle of the release, unchanged.
- Numbered paragraphs (`1`, `2`, `3`) in a gutter, so statements can point to them. The key figures table counts as a paragraph.
- Lines that a voice disputes are marked: an underline in the accent plus a light wash, and a small count of notes after the mark (outside the underline).
- Figures table: label left in secondary text, value right in primary at weight 500, comparison after it in muted text.
- Keep the release's wording exactly. Never rewrite a press release in the interface.

## Statement

- Voice: monogram 28px or color key, name in primary 500, role in muted.
- Text: 15/22, short paragraphs, quotes from the release in typographic quotes.
- Sources: one or more `¶` tags, mono or small sans, hairline border, radius 4.
- Meta: stance word or score, time. Movement shown as text ("Moved toward bearish", "from 0").
- A reply sits indented under its parent with a hairline rail, not in a nested card.

## Stance rule

- One horizontal line, ticks at both ends and a taller tick at neutral, labels "Bearish", "Neutral", "Bullish".
- One marker per voice, placed by score. The selected voice gets the accent. Others stay neutral (directions A and B) or wear their voice color (C).
- Movement since the last round: a small hollow dot at the old position and a short line to the new one.
- Above it, one line: "Where each voice stands" and the round. Nothing else.

## Round control

- Three steps: Opening, Rebuttal, Closing. A segmented control on screens where the user switches rounds, a step bar where it only shows progress.
- The current round is the only accented step. Show the closing time if it is scheduled.

## Claims ledger

- Table: claim, voices who made it (monograms), source line, status.
- Status values: `Agreed 3–1`, `Contested 2–2`, `No source in release`. Contested in the accent, agreed in muted text, no source in the toned negative color.
- The claim currently discussed gets a 2px accent rail on its left edge.
- Row height 44, hairlines, no zebra stripes.

## Verdict

- Three columns or three sections: Everyone accepts, Still disputed, The release does not say.
- Each item is one sentence with its source line or its split ("2 against 2 · ¶4").
- Closing statements: one line per voice, in their own words, with their final stance.
- Concessions: one quiet box naming who moved and why. It is the most human detail of the debate, so keep it.

## Ask the panel

- One input and one button. Placeholder "Ask the panel" or "Ask the room", no ellipsis.
- The user's question can be a bubble, aligned right, the only bubble in the product.
- The answering voice is named while it answers. One at a time.

## Mobile

- Release screen order: meta, headline, stance rule, segmented control (Release, Notes, Verdict), content, composer pinned to the bottom above the home indicator.
- Tab bar: Today, Watchlist, Voices, Archive. Line icons at 22px, labels at 11px.
- Tabs that overflow scroll horizontally with a fade on the right edge, never a word cut by the screen edge.
- Touch targets 40 to 44px.
