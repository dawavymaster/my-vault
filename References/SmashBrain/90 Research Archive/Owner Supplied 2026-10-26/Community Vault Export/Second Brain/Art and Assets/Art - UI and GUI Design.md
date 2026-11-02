> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, guide]
created: 2026-10-23
---
# Art - UI and GUI Design

**Use this for:** laying out ScreenGui menus and HUDs that look right on phone, PC, tablet and console.

Back to [[Art and Assets Home]] · Related: Skill - UI and GUI · Guide - Tweening UI · Guide - Mobile and Console Input · Extras - UI GUI · Extras - HUD Design

## Containers
- **ScreenGui** = on-screen UI. Put it in `StarterGui` and it gets copied into each player's `PlayerGui`.
- **DisplayOrder:** a higher number draws on top. Use it so a modal menu covers the HUD.
- **ResetOnSpawn** (default `true`) deletes and re-copies the UI every time the character respawns. Turn it off for UI that should keep its state.
- **ScreenInsets** (safe area): `CoreUISafeInsets` (default; keeps clear of the top bar and notches, best for buttons), `DeviceSafeInsets`, `TopbarSafeInsets`, `None` (only for non-interactive backgrounds).

## Position and size (UDim2)
- Each axis is **Scale** (percent of the parent) + **Offset** (pixels). Use **Scale** for things that should stretch with the screen, and Offset for fixed details.
- Shortcut: typing `0.5` in Studio becomes `{0.5,0},{0.5,0}`, and typing `20` becomes `{0,20},{0,20}`.
- **AnchorPoint** `(0.5,0.5)` + Position `{0.5,0},{0.5,0}` puts an object exactly in the center.

## Modifiers and constraints (add as children)
- **UIScale:** multiplies the size of the object and everything inside it (including UIStroke and UICorner). Good for hover "pop" tweens.
- **UIAspectRatioConstraint:** keeps width:height fixed (value must be > 0). Use it on square icons and buttons.
- **UISizeConstraint:** min/max pixel size. It **overrides** a layout like UIListLayout.
- **UITextSizeConstraint:** min/max font size, used with `TextScaled`.
- **AutomaticSize** (X / Y / XY): grows to fit the content. `Size` becomes the minimum. ScrollingFrames use `AutomaticCanvasSize` instead.

## Layouts
- **UIListLayout:** `FillDirection`, alignment, `Padding` (space *between* items), `Wraps` (flows onto a new line). Use **UIPadding** for space around the edges.
- There are also grid/table and page layouts (see the docs list below).

## Design rules (from Roblox's UI/UX guide)
- **Hierarchy of information:** show the most important thing first, and make it largest and most noticeable.
- Bright colors for important buttons and text, muted ones for minor things. Gray = can't use right now.
- Buttons should look pressable (a container, highlight or shadow) and change for hover, pressed and selected states.
- Build a **visual language** and write it down in a style guide. Stay consistent: the same color for the same stat everywhere.

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/ui/on-screen-containers
- https://create.roblox.com/docs/ui/position-and-size
- https://create.roblox.com/docs/ui/size-modifiers
- https://create.roblox.com/docs/ui/list-flex-layouts
- https://create.roblox.com/docs/reference/engine/classes/UIAspectRatioConstraint
- https://create.roblox.com/docs/production/game-design/ui-ux-design
