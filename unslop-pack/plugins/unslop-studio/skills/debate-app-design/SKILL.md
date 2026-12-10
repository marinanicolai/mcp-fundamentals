---
name: debate-app-design
description: "Design direction for an app where AI personas debate financial press releases: product rules, three visual directions, components, copy, references. Use on any screen of this app."
---

# Debate app design

This skill gives you the product context that unslop asks for. The app shows recent press releases from the financial sector (bank results, insurer trading updates, takeover offers, central bank statements) and lets several personas debate each one: a short seller, a long-only fund manager, a credit analyst, a former supervisor, and others the designer adds. The user reads the release, watches the voices argue, and can ask the panel questions.

Use it together with the `unslop` skill. unslop gives the method (audit, direction, nine passes). This skill gives the product: what the screens must show, what slop looks like for this kind of app, and three directions already worked out with tokens. When the work happens in Figma, also follow the `figma-unslop` skill.

The working name in the examples is "Rebuttal". The company "Kestrel Bank plc" and every figure in the examples are fictional. Replace them with the app's real name and real releases.

## What the product is about

Say it in one sentence before designing anything: **a press release, read by several experts who disagree, with every claim tied to a line of the release.** Each screen should make that sentence visible. If a screen could belong to a generic AI chat app, it has lost the product.

Four ideas carry the product. Design every screen around them.

1. **The release is the source of truth.** Every statement a persona makes points to a line of the release, shown as a paragraph tag like `¶4`. A claim with no line behind it is flagged, not hidden. This is what makes the app trustworthy, and it is the strongest anti-AI signal available: generic AI products never show their sources this precisely.
2. **Disagreement is the content.** The interesting part is where the voices split. Give "where they disagree" its own space with names on each side. Agreement is a short summary.
3. **Stance is the signature data.** One consistent way to show where each voice stands, from bearish to bullish, used everywhere: a feed item, the debate header, the verdict. Show how it moved between rounds. One visual language for stance, never three.
4. **Voices are people with jobs, not robots.** A persona is a name, a role and a way of arguing. No robot avatars, no AI-generated faces, no glowing rings, no "AI Analyst" badge. Monograms, or one muted color per voice, are enough.

## Objects and their names

Use these names in the interface and in the code, so the design and the product stay aligned.

| Object    | What it is                                         | Shown as                               |
| --------- | -------------------------------------------------- | -------------------------------------- |
| Release   | the press release, with issuer, type, time, source | a document with numbered paragraphs    |
| Voice     | a persona: name, role, stance                      | monogram or color key, name, role      |
| Round     | a phase of the debate: opening, rebuttal, closing  | a segmented control or a step bar      |
| Statement | what a voice says in a round                       | text plus one or more `¶` tags         |
| Claim     | a sentence the debate keeps returning to           | a row in a claims list with a status   |
| Stance    | a voice's position, −2 bearish to +2 bullish       | a point on one horizontal axis         |
| Verdict   | the summary after closing                          | accepted, disputed, not in the release |

## How to work on a screen

1. Find out what the designer has: a Figma link (use `figma-unslop`), code (use `unslop` directly), or only an idea (start from one of the directions below).
2. Read [references/product-slop.md](references/product-slop.md) and add its signs to the unslop audit. They are the tells specific to AI and finance products.
3. Write the five direction lines from unslop. Start from the closest direction in [references/directions.md](references/directions.md), or derive a new one. Show it and wait for a yes.
4. Run the nine unslop passes. Use [references/components.md](references/components.md) for the anatomy of each product component, and [references/copy.md](references/copy.md) for wording, figures and persona voice.
5. Before the visuals pass, look at the finished examples in `examples/` (screenshots in `examples/screens/`) and the outside references in [references/inspiration.md](references/inspiration.md). Take qualities, never layouts.

## Starting again from zero is allowed

If the current design is mostly slop, with a template layout, purple gradients, chat bubbles and no idea of its own, say so plainly and offer to rebuild the screen from one of the three directions instead of patching it. The designer can also ask for a full restart at any time. Keep the product's features and content, change everything else.

## The three directions

Full tokens, fonts and reasoning are in [references/directions.md](references/directions.md). Coded examples are in `examples/`.

- **A, Proof.** The release as a printer's proof on warm paper, the voices marking it up in the margin in editor's red. Newsreader and Instrument Sans. For an app that wants to feel like serious reading.
- **B, Desk.** A dark graphite desk for people who read releases all day. Geist and Geist Mono, one amber accent, the share price since the release as the main chart, and a ledger of claims with their status. For a professional, data-dense product.
- **C, Round.** A light room where each voice owns one muted color. Schibsted Grotesk and IBM Plex Mono, a slope chart of how each stance moved across rounds, closing statements and a three-part verdict. For a product that wants to feel like listening to a panel.

## Rules that hold in every direction

- Every statement shows at least one `¶` tag. A statement without a source gets a quiet "No source in release" mark.
- Figures follow one format per screen: `£1.5bn`, `£612m`, `18.4%`, `220bp`, `−4.1% vs Q3 2025`. Use the real minus sign `−`, tabular figures, and say what a change compares to. Apply `tabular-nums` to figures only, since some fonts also fix the width of punctuation.
- Stance uses one scale everywhere, −2 to +2, with the words bearish and bullish at the ends. Green and red are not stance colors. They are for price changes only, and toned down.
- One live indicator, a small static dot with text like "Round 2 of 3". No pulsing, no typing shimmer, no animated ellipsis on every voice.
- A quiet line saying the debate is not investment advice belongs on release and verdict screens, set in muted text near the source. Persona stances are opinions, not buy or sell calls, so never style them like trading signals.
- Each release keeps its source and time visible: issuer, type, regulatory channel if any, and the exact time in the market's time zone.
