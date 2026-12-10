# Install the pack

The pack is a Claude plugin: four skills in one file. Pick the section for the tool you use. If you use claude.ai and Claude Code with the same account, install it on claude.ai: according to Anthropic's documentation, the plugin then shows up in Claude Code too.

## claude.ai (browser) or Claude Desktop

You need a paid plan (Pro, Max, Team or Enterprise) with code execution turned on: Settings, then Capabilities, then "Code execution and file creation" (called "Create and edit files" in the newer interface). On a Team or Enterprise account, whoever manages the account must first allow skills in Organization settings, then Plugins & skills.

1. **Add the plugin.** Customize, then Plugins, then Add, then **Upload plugin**, and pick `zips/unslop-studio-plugin.zip`.
   If your menu only offers skills: Customize, then Skills, then Add, then **Upload skill**, and import the four files in `zips/skills/` one by one. Turn each skill on after importing it.
2. **Create a project.** "+ New Project", name it for example "App design". Click "Set project instructions" and paste the whole content of `instructions/CLAUDE.md`. This text tells Claude who you are, what you're working on and in which order to use the skills.
3. **Connect Figma** with `02-figma-mcp.md`, and Mobbin if you take the subscription (`03-mobbin.md`).
4. **Test it.** In the project, write: "Which skills do you have for the debate app? Summarize direction B in five lines." Claude should name `debate-app-design`, `unslop`, `figma-unslop` and `apple-design`, and describe the "Desk" direction.

## Claude Code

In a terminal:

```bash
claude plugin marketplace add /path/to/unslop-pack
claude plugin install unslop-studio@unslop-pack
```

Replace `/path/to/unslop-pack` with where you unzipped the folder. Then start a new session, or type `/reload-plugins` in an open one.

Then copy `instructions/CLAUDE.md` to the root of the app's folder. If there's already a `CLAUDE.md`, paste the content at the end.

Without the plugin, you can also copy the four folders in `plugins/unslop-studio/skills/` into `~/.claude/skills/`.

If you already installed unslop from its author's repository, keep only one of the two versions, otherwise they get in each other's way.

## Check that everything works

Ask Claude: "List the skills you have and tell me if you see the Figma tools." If it doesn't see the skills, redo the import step. If it doesn't see Figma, go to the next guide.

Sources: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Skills, how to](https://claude.com/docs/skills/how-to), [Plugins](https://claude.com/docs/plugins/overview), [Projects](https://support.claude.com/en/articles/9519177), [Claude Code plugins](https://code.claude.com/docs/en/plugins/install).
