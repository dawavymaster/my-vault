> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# InputActionLabel

> [!warning] Studio beta
> The Input Action System guide checked 2026-10-22 still says to enable File > Beta Features > InputActionLabel. [Input Action System](https://create.roblox.com/docs/input/input-action-system).

A GuiObject that draws the current binding for an [[InputAction Types|InputAction]]. Parent it under a ScreenGui or SurfaceGui and set its `InputAction` property. It updates when the device changes or the player rebinds.

What it draws, in order: the binding's `DisplayImage`, then platform key art, then `DisplayName`, then the platform key string, then a placeholder. Composite bindings with modifiers show several icons separated by plus.

The [[Input Action System]] itself is released. This label is the part that was still gated. If the beta checkbox is gone in your Studio, treat this warning as stale and move the note. Until then, draw hints from [[PreferredBinding]] if you need them in a live game.

## Links
[[PreferredBinding]] · [[InputBinding]] · [[Input Action Manager]] · [[Current Engine]]
