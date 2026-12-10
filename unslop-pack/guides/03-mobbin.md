# Mobbin in Claude

[Mobbin](https://mobbin.com) is a library of screenshots from real apps, organized by screen and by flow (onboarding, news feed, product page, checkout). With its MCP server, Claude searches real examples itself before proposing a design, instead of relying on its memory. It's the best antidote to the "AI look": you start from what Robinhood, Revolut or Perplexity do, not from a generic template.

## What it costs

The MCP server requires a paid plan. The free plan has no access to it.

| Plan | Billed yearly            | Billed quarterly           |
| ---- | ------------------------ | -------------------------- |
| Pro  | $10 a month, $120 a year | $15 a month, $45 a quarter |
| Team | $16 per member per month | $24 per member per month   |

Limit: 60 requests a minute. Prices checked on 11 December 2026 at [mobbin.com/pricing](https://mobbin.com/pricing).

## Connect Mobbin

**claude.ai and Claude Desktop.** Customize, then Plugins, then Discover, search for **Mobbin**, then Add, and connect your Mobbin account. On a Team or Enterprise account, whoever manages it must make it available first. Another way: Customize, then Connectors, then "+ Add", then "Add custom connector", with the address `https://api.mobbin.com/mcp`.

**Claude Code.**

```bash
claude plugin marketplace add mobbin/skills
claude plugin install mobbin@mobbin
```

Then `/mcp`, pick mobbin, then Authenticate.

Mobbin's documentation: [Claude Desktop and web](https://docs.mobbin.com/mcp/clients/claude-desktop-web), [Claude Code](https://docs.mobbin.com/mcp/clients/claude-code-cli).

## Searches to run for this app

Paste them into Claude as they are, one at a time. Say iOS or web depending on your target.

1. "Search Mobbin for news article screens that show several viewpoints on the same story."
2. "Search for stock detail screens in investing apps that show news and analyst opinions."
3. "Search for AI answers that cite their sources line by line."
4. "Search for comment threads with nested replies in a news or finance app."
5. "Search for finance app onboardings that explain risk without scaring people."
6. "Search for empty watchlist screens."
7. "Search for segmented controls and tabs in news apps."

Apps to look at first: Robinhood, Public, Revolut, Perplexity, Particle, Ground News, Bloomberg, Financial Times, Semafor.

Tip: ask Claude to save what it finds into a Mobbin collection ("Create a Mobbin collection called Debate app references and save the five best screens"). You'll find it on mobbin.com, and you can download the full-resolution images for your Figma moodboard.

## Without a subscription

You can browse [mobbin.com](https://mobbin.com/explore/web) in your browser with a free account, with limited access, then drag screenshots into the conversation. Claude analyzes them like any other image.
