# Three directions

Each direction is written the way unslop asks: product, character, world, moments, signature. Then the tokens, in OKLCH for code and hex for Figma variables. Coded screens are in `../examples/`, screenshots in `../examples/screens/`.

These are starting points. If none fits the designer's brand or audience, derive a fourth with the same five lines. Never mix two directions on one screen.

---

## A, Proof

- **Product.** Expert voices read a financial press release and mark it up, line by line.
- **Character.** Exact, literate, a little severe.
- **World.** A printer's proof on the editor's desk, red pencil in the margin.
- **Moments.** The release itself set as a document with numbered paragraphs and red underlines where the voices object. The stance rule above it.
- **Signature.** Margin notes keyed to paragraph numbers (`¶4`), in editor's red.

Choose it when the app should feel like serious reading, for a general or retail audience that trusts newspapers more than terminals.

### Tokens

| Role                          | OKLCH                      | Hex     |
| ----------------------------- | -------------------------- | ------- |
| Paper, page background        | oklch(0.972 0.007 85)      | #f8f5f1 |
| Sheet, the release and inputs | oklch(0.992 0.004 85)      | #fefcf9 |
| Raised, selected tab          | oklch(0.948 0.009 85)      | #f0ede7 |
| Ink, primary text             | oklch(0.23 0.012 60)       | #211c17 |
| Ink 2, secondary text         | oklch(0.43 0.012 60)       | #554e49 |
| Ink 3, muted text             | oklch(0.55 0.01 60)        | #76706c |
| Hairline                      | ink at 10%, 16% for inputs |         |
| Red, the only accent          | oklch(0.52 0.16 28)        | #b33830 |
| Red wash, behind marked text  | red at 8%                  |         |

- Type: Newsreader (optical sizes) for headlines, the release and questions; Instrument Sans for everything else. Weights 400 and 500.
- Sizes: headline 44/1.08 desktop, 28 to 32 mobile; release body 17/1.62 serif; interface 15/22.
- Radius: 4 on the release sheet (paper has sharp corners), 8 on controls.
- Depth: hairlines, one 1px shadow on the sheet.
- Red covers a few percent of the screen: marked text, paragraph numbers that carry notes, the selected voice, the logo caret.

---

## B, Desk

- **Product.** A working desk for people who read financial releases all day and want the argument next to the price.
- **Character.** Fast, precise, calm under load.
- **World.** A trading desk at 07:00, screens on, coffee, amber ticker light.
- **Moments.** The share price since the release, one amber line against the previous close. The claims ledger with each claim's status.
- **Signature.** Signed stance scores in mono, like `−2` and `+2 from +1`, in a four-cell strip.

Choose it for a professional audience (analysts, PMs, IR teams) who expect density and keyboard shortcuts.

### Tokens

| Role                     | OKLCH                       | Hex     |
| ------------------------ | --------------------------- | ------- |
| Deepest surface, sidebar | oklch(0.155 0.003 270)      | #0c0c0d |
| Page background          | oklch(0.18 0.003 270)       | #111213 |
| Card                     | oklch(0.205 0.003 270)      | #171719 |
| Raised, active row       | oklch(0.245 0.004 270)      | #202022 |
| Primary text             | oklch(0.94 0.002 270)       | #eaebec |
| Secondary text           | oklch(0.74 0.006 270)       | #a9abaf |
| Muted text               | oklch(0.6 0.008 270)        | #7e8085 |
| Hairline                 | white at 8%, 13% for inputs |         |
| Amber, the only accent   | oklch(0.8 0.13 75)          | #eeb154 |
| Text on amber            | oklch(0.2 0.03 75)          | #1e1406 |
| Negative change          | oklch(0.68 0.15 25)         | #e66e68 |
| Positive change          | oklch(0.75 0.12 155)        | #6ac48c |

- Type: Geist for the interface, Geist Mono for every figure, time, ticker and `¶` tag. Weights 400 and 500, 600 for the wordmark only.
- Sizes: page title 28/1.2, interface 14/20, mono 12/16, key figures 28 mono.
- Radius: 8 controls, 10 to 14 cards.
- Depth: surface steps and hairlines, an inset top highlight on the active row. No shadows.
- Primary button is off-white with dark text. Amber marks the live state, the selected voice and the price line.

---

## C, Round

- **Product.** A panel of four voices argues about a release in rounds, and the app shows how the room moved.
- **Character.** Open, spoken, even-handed.
- **World.** A broadcast studio roundtable, four chairs, a moderator's card.
- **Moments.** The slope chart of stance across opening, rebuttal and closing, one colored line per voice. The verdict in three columns.
- **Signature.** Each voice owns one muted color, used only for that voice: name, rail, chart line. The logo is the four colors as bars.

Choose it when the app should feel approachable and conversational, or when the user can join the debate by asking questions.

### Tokens

| Role                       | OKLCH                         | Hex     |
| -------------------------- | ----------------------------- | ------- |
| Page background            | oklch(0.982 0.002 250)        | #f8f9fa |
| Card                       | oklch(1 0 0)                  | #ffffff |
| Raised                     | oklch(0.955 0.003 250)        | #eff0f2 |
| Primary text               | oklch(0.2 0.01 260)           | #13161b |
| Secondary text             | oklch(0.42 0.01 260)          | #4a4d53 |
| Muted text                 | oklch(0.55 0.01 260)          | #6e7278 |
| Hairline                   | primary at 9%, 15% for inputs |         |
| Voice 1, short seller      | oklch(0.52 0.14 25)           | #ab413e |
| Voice 2, credit analyst    | oklch(0.62 0.12 70)           | #b47825 |
| Voice 3, former supervisor | oklch(0.5 0.09 250)           | #386695 |
| Voice 4, long-only PM      | oklch(0.55 0.1 155)           | #3a8357 |

- Type: Schibsted Grotesk (designed for a news group, fits the subject) for everything, IBM Plex Mono for figures and stance numbers. Weights 400 and 500.
- Sizes: headline 40/1.1, interface 15/22, mono 12/16.
- Radius: 8 to 10 controls, 16 panels, 14 on the user's question bubble with one 4px corner.
- Depth: white cards with a hairline and one small neutral shadow.
- Voice colors are the only hues. They are categorical, so they never mean good or bad. The primary button is near-black.
- More than four voices: add hues at the same lightness and chroma, spaced around the wheel, and test them side by side.

---

## Picking between them

| Question    | A Proof                 | B Desk                   | C Round             |
| ----------- | ----------------------- | ------------------------ | ------------------- |
| Audience    | curious readers, retail | professionals            | broad, mobile-first |
| Main device | phone and laptop        | large desktop screen     | phone               |
| What leads  | the release text        | the price and the claims | the voices          |
| Density     | low                     | high                     | medium              |
| Theme       | light, warm             | dark                     | light, neutral      |
