# Unslop pack for the debate app

This pack teaches your Claude how to "unslop" a design: take a screen that looks AI-generated (purple gradients, emoji, identical cards, shouty copy) and turn it into a designed interface with a character that belongs only to your app. It already knows your subject, personas debating press releases from the financial sector, and it knows how to work in Figma.

You don't have to explain anything to it. Once the pack is installed, it knows what to read, in which order to work, and what not to do (touch your original file, change direction without asking you, generate paid images).

## Where to start

1. **Open `overview.html`** in your browser. It shows the three directions designed for the app and the references picked for you.
2. **Install the pack** with `guides/01-install.md`. About five minutes.
3. **Connect Figma** with `guides/02-figma-mcp.md`.
4. **Run the first audit** with the first prompt in `guides/05-prompts.md` and a link to one of your screens.

## What's inside

| Item                      | Where                                                                               | What it's for                                                                                    |
| ------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| The plugin, four skills   | `plugins/unslop-studio/` and `zips/`                                                | What Claude knows how to do, see below                                                           |
| Project instructions      | `instructions/CLAUDE.md`                                                            | Paste into your claude.ai project instructions, or put at the root of the project in Claude Code |
| Three designed directions | `overview.html`, code in `plugins/unslop-studio/skills/debate-app-design/examples/` | Full screens (desktop and mobile) to start from something concrete                               |
| References                | `overview.html` and `.../references/inspiration.md`                                 | 18 annotated screenshots and about thirty links, checked on 11 December 2026                     |
| Guides                    | `guides/`                                                                           | Install, Figma, Mobbin, checklist, prompts                                                       |

The four skills:

- **`debate-app-design`**, written for your app. The product rules (every argument points to a line of the release, one stance scale, the voices are people with jobs), the three directions with hex colors for Figma, the components, how each persona writes, and the AI tells specific to finance products.
- **`unslop`**, the method: audit, a five-line direction, nine passes in order (spacing, color, icons, copy, type, layout, details, visuals, motion). By Damir Sokolovsky, licensed CC BY 4.0.
- **`figma-unslop`**, the same method through Figma: Claude reads your frames, runs the audit, then edits a copy or gives you a layer-by-layer list of fixes.
- **`apple-design`**, for motion, gestures and transitions. By Emil Kowalski, MIT license.

## You can redo everything from scratch

The pack doesn't force you to keep what you have. If a screen is too far off, ask Claude to rebuild it from one of the three directions, or to derive a new one from your product. It keeps your features and content and redoes the rest. The "Start from scratch" prompt is in `guides/05-prompts.md`. The three directions are starting points, not a fixed choice.

## The two subscriptions that matter

- **Figma**: for Claude to read your files properly, you need a Full or Dev seat. A View or Collab seat is limited to 20 calls a month. Details in `guides/02-figma-mcp.md`.
- **Mobbin**, optional: $10 a month billed yearly. Claude can then search real screens from apps like Robinhood or Perplexity before proposing anything. Details in `guides/03-mobbin.md`.

## Good to know

- Kestrel Bank and every figure in the mockups are made up. Replace them with your real releases.
- "Rebuttal" is a working name for the mockups. Claude will use your app's real name.
- Screenshots of third-party sites are for internal reference and belong to their owners.
