# Install the pack

## Claude Code

```bash
claude plugin marketplace add /path/to/design-pack
claude plugin install design-studio@design-pack
```

Start a new session, or type `/reload-plugins`. Then paste `instructions/CLAUDE.md` at the end of the `CLAUDE.md` in `ai-marketplace`.

## claude.ai or Claude Desktop

1. Customize, then Plugins, then Add, then **Upload plugin**, and pick `zips/design-studio-plugin.zip`. If you only see skills, upload the zips in `zips/skills/` one by one.
2. Create a project called "App design" and paste `instructions/CLAUDE.md` into its instructions.
3. Connect Figma with `02-figma-mcp.md`.
4. Test it: "Summarize app direction B in five lines." Claude should describe the Bench.

## If you already have the debate pack

`unslop` and `apple-design` are the same in both packs. If you upload skills one by one, add only `app-design` and `app-figma`. The names don't clash with `debate-app-design` and `figma-unslop`, so both packs can stay.

## If you want to submit it to the app

Submit `app-design` and `app-figma` only. `unslop` carries three `.mjs` scripts, which the app blocks today. The example pages in `app-design` also have a few lines of inline script for the theme switch and J / K, so remove `examples/*/*.html` if the scan objects.
