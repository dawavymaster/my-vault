---
title: "Figma MCP session recipe"
tags: [tools, figma, mcp, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Figma MCP session recipe

## Purpose
The exact call order for a Figma task with the official Figma MCP. Owner rule: all UI art and clothing art is designed in Figma. Most use_figma failures come from skipping this order.

## Mechanism (from the server instructions and the figma-use skill)
1. **The file key.** Parse it from the URL. In `figma.com/design/:fileKey/...?node-id=1-2`, the node id becomes `1:2`. For a branch URL, use the branchKey as the file key.
2. **`create_session(fileKey, task)`** comes first, before any other file tool, including read-only ones. Reuse the returned session id.
3. **New file?** Use `create_new_file` first (only after loading the `figma-create-new-file` skill), then create the session.
4. **Load the `figma-use` skill before every `use_figma` call.** The server marks it MANDATORY.
5. **`search_design_system`** is the first design-system lookup when building UI, so existing components and variables get reused.
6. **`use_figma(code)`** runs Plugin API JavaScript. Key rules from the skill:
   - plain JavaScript with top-level `await` and `return`, no async wrapper, no `figma.closePlugin()`;
   - **only the returned value comes back.** `console.log` is invisible;
   - **return every created or mutated node id.** No state persists between calls, so pass ids as string literals next time;
   - pages: `await figma.setCurrentPageAsync(page)`, at most once per call. Context resets to the first page on every call. Multi-page work is split into parallel calls;
   - text: load the font with `await`, then mutate, then return ids. Check style names with `listAvailableFontsAsync()`. Never guess "SemiBold" versus "Semi Bold";
   - new top-level nodes get placed away from (0, 0);
   - `setBoundVariableForPaint` returns a new paint, which must be reassigned;
   - `await` every promise.
7. **Look at the result.** Take one screenshot after composing and one after a fix (`get_screenshot`, or the inline capture helper the skill describes). Stop once the requirements pass.
8. **On an error,** obey `safeToRetryWithoutCanvasRead`. If the same error happens twice, read the API definition once and fix the root cause.

## Recipe skeleton
```text
1. create_session(fileKey="<key>", task="Skins328 shirt template detail pass")
2. Skill: figma:figma-use   (load before use_figma)
3. use_figma: read pass -> return frame ids + names of the target templates
4. use_figma: write pass (shapes only, no text on clothing) -> return {createdNodeIds, mutatedNodeIds}
5. get_screenshot(nodeId) -> inspect at 100% and 400%
6. export (note 52) -> PIL validator (note 56) -> owner review
```

## Applying it to SMASH
- **Clothing templates:** the existing Skins327 scripts (`_lib/figma_prelude.js` and `figma_detail.js`) already follow these rules. They build per-panel frames, use shapes only, and return ids. Reuse them ([52](52%20Figma%20Plugin%20API%20clothing%20template%20builder.md)).
- **UI** must reuse the Theme089 / Inked Steel chrome, with **no "AI look"**: no rounded rectangles with thin coloured strokes and corner glints (owner 2026-10-25). `search_design_system` should find Theme089 components first ([53](53%20Figma%20components%20variants%20and%20variables%20for%20Theme089.md)).
- **No text in clothing textures**, and the moderation rules apply to all textures.
- **The Obsidian vault is mandatory before the work:** read `11 UI and UX/SMASH UI/` and `91 Shared References/Reference Collections/` and inspect the reference images.

## Failure checklist
- `use_figma` called without the skill loaded.
- No `create_session`.
- Wrapping the code in an async IIFE.
- Relying on `console.log`.
- Losing node ids between calls.
- Switching pages several times in one call.
- An unloaded font, giving "Cannot write to node with unloaded font".
- A palette tool on `figma-desktop`. That server failed with ECONNREFUSED in this session, so use the official `plugin_design_figma` server.

## Sources
- Figma MCP server instructions (this session): file-key parsing, create_session first, skills and the code-to-design workflow.
- `figma-use` skill SKILL.md (local plugin cache 2.2.127): the critical rules list (lines 24 to 45, read 2026-10-25).
- Local `Blender/Skins327/_lib/figma_prelude.js` and `figma_detail.js`.

## Evidence limits
Figma tools weren't called in this research. The rules come from the skill and server text as of plugin version 2.2.127.

## Next exercise
In the owner's skin file, run a read-only `use_figma` that returns the names and sizes of all 585×559 frames. That confirms the session flow without writing anything.

Related: [Track P index](INDEX.md) · [52 template builder](52%20Figma%20Plugin%20API%20clothing%20template%20builder.md) · [E39 Figma workflow](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/39%20Figma%20workflow%20for%20game%20UI.md) · [Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md)
