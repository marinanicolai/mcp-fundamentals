---
name: figma-unslop
description: "Unslop a design that lives in Figma: read frames through the Figma MCP server, audit them, propose a direction, then redline or edit a duplicate on the canvas. Use with any Figma link."
---

# Figma unslop

How to run the `unslop` method on a design that lives in Figma, through the official Figma MCP server. The designer works in Figma, so the result must land in Figma or as a redline she can apply there, not only as code.

For this product, read `debate-app-design` first. It holds the product rules and the three directions.

## 0. Check the connection

Look at the tools you have. The Figma remote server exposes, among others:

- reading: `get_screenshot`, `get_metadata`, `get_design_context`, `get_variable_defs`, `search_design_system`, `get_libraries`
- writing: `use_figma` (create and edit content on the canvas), `generate_figma_design` (send a running web page into Figma as layers), `create_new_file`

If no Figma tool is available, stop and point the designer to the setup guide shipped with this pack (`guides/02-figma-mcp.md`). If reading works but `use_figma` is missing, a local desktop server entry (`127.0.0.1:3845`) is often shadowing the remote one. Removing it and restarting the client usually brings the write tools back. Without write access, the workflow still works: you deliver a redline instead of editing.

Tool names change. Trust the list the server gives you over this file.

## 1. Get a link, one frame at a time

The remote server works from links, not from the current selection. Ask for the link to one frame: in Figma, right-click the frame, then Copy/Paste as, then Copy link to selection. Work on one screen or one large section per call. Very large frames can fail without an error, so split them.

## 2. Read before judging

For each frame:

1. `get_screenshot` to see it. In some Claude clients the screenshot arrives as a description rather than pixels. If so, ask the designer for an exported PNG of the frame as well, so you judge what people see.
2. `get_metadata` for the layer tree: names, sizes, positions, auto layout.
3. `get_variable_defs` for the variables and styles in use: colors, type, spacing.
4. `get_design_context` on smaller parts when you need exact values.

Note what the file already has: a component library, variables, text styles. Good systems are kept and used correctly, not replaced.

## 3. Audit and direction

Run the unslop audit (`unslop/references/signs.md`) plus the product signs (`debate-app-design/references/product-slop.md`). List each sign with the layer name where it lives, so the designer can find it.

Write the five direction lines. Show the audit and the direction, and wait for a yes before changing anything. If the screen is heavy slop, say that rebuilding from one of the three directions may be faster than patching, and let her choose.

## 4. Deliver, in the way her setup allows

Pick the first option that is available, and say which one you are using.

**A. Edit on the canvas with `use_figma`.**

- Never edit the original. Duplicate the page or the frame first and name the copy, for example `Debate, unslopped v1`. Keep the original next to it for comparison.
- Small steps, one unslop pass at a time, in the same conversation. Check with `get_screenshot` after each pass.
- Use her existing components, variables and text styles. Name the ones you use in each instruction. When a value has no variable yet, propose one rather than hardcoding.
- Fonts must be available in Figma. Google Fonts work. A font installed only on someone's machine does not.
- `use_figma` cannot place images on its own. Leave a correctly sized frame named for the image it should hold.
- Auto layout everywhere: gaps and paddings on the 4px scale, `hug` and `fill` instead of fixed widths where content changes.

**B. Build in code, then send to Figma.** In Claude Code, build the screen as HTML and CSS, open it in a browser, and use `generate_figma_design` to bring it into her file as editable layers. Good for a full rebuild from a direction.

**C. Redline only.** When nothing can be written, deliver a redline table she can apply by hand:

| Layer            | Problem                         | Change to                          |
| ---------------- | ------------------------------- | ---------------------------------- |
| `Header/Title`   | Weight 800, 36px, gradient fill | Newsreader 400, 44/48, solid `ink` |
| `Card/Statement` | Padding 13 / 17, radius 24      | Padding 20, radius 12              |

Group rows by unslop pass, in pass order. Give exact values, never "a bit more space".

## 5. Variables to create

When the file has no real system yet, propose a variable collection before editing screens:

- `color/surface/*`, `color/text/primary|secondary|muted`, `color/line`, `color/accent`, and for direction C `color/voice/1..4`. Hex values are in `debate-app-design/references/directions.md`.
- `space/4 … space/128` following the unslop scale.
- `radius/control` 8, `radius/card` 12 to 16, `radius/panel` 16 to 20.
- Text styles: display, title, body, small, mono figures. Two weights.

Create them with `use_figma` if she agrees, or list them for her to create.

## 6. Check and report

Compare the duplicate with the original side by side with `get_screenshot`. Run the unslop checklist. The report starts with the before and after, then a few lines per pass, then anything left for her to decide, like image slots or copy that needs a real figure.

## Good habits from Figma's own guidance

- Put a link in every request that touches the canvas.
- Stay in one conversation for one piece of work, so the context carries over.
- Work on a duplicate before touching a production file.
- Brief the agent like a teammate: which library, which components, which variables, which mode.
