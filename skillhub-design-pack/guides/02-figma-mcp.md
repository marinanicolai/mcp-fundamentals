# Connect Claude to Figma

Figma publishes an official MCP server. Once connected, Claude can read your frames (screenshot, layers, variables, styles) and, depending on the tool and your plan, edit the canvas itself. This guide is carried over from the debate pack; plans and limits can change, so check the links at the bottom.

**Before connecting it for work.** The Figma server and Mobbin are outside services. Check that your organization allows Claude to read Skillhub frames through them. The skills work without either: give Claude a PNG export and it returns a list of fixes.

## What to know first

- **The server to use** is the remote one, `https://mcp.figma.com/mcp`. It works without the Figma app open, and it's the only one that can write to your files. The local server from the desktop app (`127.0.0.1:3845`) can't write: avoid it.
- **Your Figma seat matters.** With a View or Collab seat, or on the Starter plan, you only get 20 calls a month, which goes in one session. With a Full or Dev seat on a Professional plan, you get 200 calls a day and 10 a minute. For real work, you need a Full or Dev seat.
- **For Claude to write on the canvas**, you need a Professional, Education, Organization or Enterprise plan and edit access to the file. Figma announced in March 2026 that writing is free during the beta and will later become a usage-based paid feature.

## claude.ai and Claude Desktop

1. Customize, then Connectors, then search for **Figma** in the directory (official listing: [claude.com/connectors/figma](https://claude.com/connectors/figma)).
2. Click Connect, sign in to Figma and allow access ("Allow access").
3. In each conversation, turn the connector on with the "+" button, then Connectors.

In Claude Desktop, Figma also documents a path through the sidebar: Plugins, search for Figma, then Connect. The official plugin adds Figma's own skills for writing on the canvas.

What's still uncertain: the connector's listing on claude.ai (browser) only shows reading tools. Reading definitely works. Writing is only confirmed in Claude Code and in the Claude Desktop plugin. If Claude says it can't edit your file, ask it for a list of fixes (a redline): the `skillhub-figma` skill is built for that.

## Claude Code

Figma's recommended method installs the server and its skills:

```bash
claude plugin install figma@claude-plugins-official
```

Restart Claude Code, type `/plugin`, Installed tab, pick figma, press Enter to connect, then "Allow access".

Manual method, without Figma's skills:

```bash
claude mcp add --transport http figma https://mcp.figma.com/mcp --scope user
```

Then `/mcp`, pick figma, then Authenticate.

## Working with Claude in Figma

- **Share a link, not a selection.** The remote server can't see what you select. Right-click the frame, then Copy/Paste as, then **Copy link to selection**, and paste the link in your message.
- **One frame at a time.** Very large frames can fail without an error message. Split by screen or by large section.
- **Stay in the same conversation** for one piece of work, so Claude keeps the context.
- **Work on a copy.** The skill asks Claude to duplicate the frame before editing it. Check that it does.
- **Fonts.** Claude can only use fonts available in Figma (Google Fonts, team fonts). A font installed only on your computer won't work. The fonts of the three directions (Source Serif 4, Source Sans 3, Source Code Pro, IBM Plex Sans, IBM Plex Mono, Public Sans) are all on Google Fonts.
- **Images.** Claude can't place images on its own. It leaves a correctly sized, named frame for you to fill.
- Ready-to-paste prompts are in `05-prompts.md`.

## If it doesn't work

| What you see                              | What to do                                                                                                                                                                                                     |
| ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Claude sees no Figma tools                | Check the connector is on in the conversation ("+", then Connectors)                                                                                                                                           |
| Claude reads but can't write              | An entry pointing to the local server (`127.0.0.1:3845`) often hides the remote one: remove it (`claude mcp remove figma-desktop` in Claude Code) and restart. Otherwise, check your plan and your edit access |
| A "limit reached" message                 | Your seat is View or Collab, or your plan is Starter: 20 calls a month. You need a Full or Dev seat                                                                                                            |
| An authentication error after a few weeks | Reconnect the connector or run Authenticate again                                                                                                                                                              |
| Empty result on a large screen            | Send a smaller part of the frame                                                                                                                                                                               |

## An alternative worth knowing

[Figma Make](https://help.figma.com/hc/en-us/articles/31304412302231-Explore-Figma-Make) turns a design into a working prototype directly in Figma, without Claude. Useful to test a direction with real interactions.

Sources: [Figma MCP documentation](https://developers.figma.com/docs/figma-mcp-server/), [remote server installation](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation), [Claude and Figma](https://help.figma.com/hc/en-us/articles/39888612464151-Claude-and-Figma-Set-up-the-MCP-server), [tools and prompts](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts), [write to canvas](https://developers.figma.com/docs/figma-mcp-server/write-to-canvas), [limits and FAQ](https://help.figma.com/hc/en-us/articles/39252411778583), [March 2026 announcement](https://www.figma.com/blog/the-figma-canvas-is-now-open-to-agents/).
