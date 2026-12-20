# mcp-fundamentals

Design packs and standalone skills for Claude.

## Design packs

Each pack is a Claude Code plugin marketplace with four skills, three example design directions, and setup guides.

| Pack | Plugin | For |
| --- | --- | --- |
| [`design-pack`](design-pack/START-HERE.md) | `design-studio` | The app's screens, in Figma and in code |
| [`skillhub-design-pack`](skillhub-design-pack/START-HERE.md) | `skillhub-studio` | Skillhub's screens, in Figma and in code |
| [`unslop-pack`](unslop-pack/START-HERE.md) | `unslop-studio` | A finance debate app built in Figma |

To install one in Claude Code, for example `design-pack`:

```bash
claude plugin marketplace add /path/to/design-pack
claude plugin install design-studio@design-pack
```

For claude.ai and Claude Desktop, see `guides/01-install.md` in each pack.

## Standalone skills

| File | Use it for |
| --- | --- |
| `codingphase-ad-manager.skill` | Diagnosing and scaling Meta ad accounts |
| `codingphase-seo.skill` | Planning, running and auditing SEO campaigns |
| `codingphase-vsl.skill` | Writing video sales letter scripts |

## Credits

`unslop` is by Damir Sokolovsky (CC BY 4.0). `apple-design` is by Emil Kowalski (MIT).
