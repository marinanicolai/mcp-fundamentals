# Mobbin in Claude

[Mobbin](https://mobbin.com) is a library of screenshots from real apps, organized by screen and by flow (onboarding, news feed, product page, checkout). With its MCP server, Claude searches real examples itself before proposing a design, instead of relying on its memory. You start from what real products do, not from a generic template.

## What it costs

The MCP server requires a paid plan. The free plan has no access to it.

| Plan | Billed yearly            | Billed quarterly           |
| ---- | ------------------------ | -------------------------- |
| Pro  | $10 a month, $120 a year | $15 a month, $45 a quarter |
| Team | $16 per member per month | $24 per member per month   |

Limit: 60 requests a minute. Prices carried over from the debate pack, so check [mobbin.com/pricing](https://mobbin.com/pricing).

## Connect Mobbin

**claude.ai and Claude Desktop.** Customize, then Plugins, then Discover, search for **Mobbin**, then Add, and connect your Mobbin account. On a Team or Enterprise account, whoever manages it must make it available first. Another way: Customize, then Connectors, then "+ Add", then "Add custom connector", with the address `https://api.mobbin.com/mcp`.

**Claude Code.**

```bash
claude plugin marketplace add mobbin/skills
claude plugin install mobbin@mobbin
```

Then `/mcp`, pick mobbin, then Authenticate.

Mobbin's documentation: [Claude Desktop and web](https://docs.mobbin.com/mcp/clients/claude-desktop-web), [Claude Code](https://docs.mobbin.com/mcp/clients/claude-code-cli).

## Searches to run for Skillhub

Paste them into Claude one at a time, for web.

1. "Search Mobbin for app directories or plugin marketplaces with a detail page."
2. "Search for code review screens with inline comments."
3. "Search for approval queues in admin tools."
4. "Search for version history screens that show who approved each version."
5. "Search for multi-step review flows with a visible stepper."
6. "Search for forms that build a configuration and show the code."
7. "Search for empty states in admin queues."

Products to look at first: GitHub, Linear, Raycast, Vercel, Slack app directory.

Tip: ask Claude to save what it finds into a Mobbin collection ("Create a Mobbin collection called Skillhub references and save the five best screens"). You'll find it on mobbin.com, and you can download the full-resolution images for your Figma moodboard.

## Without a subscription

You can browse [mobbin.com](https://mobbin.com/explore/web) in your browser with a free account, with limited access, then drag screenshots into the conversation. Claude analyzes them like any other image.
