> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SelectionBox

> [!success] Checked 2026-10-22
> [SelectionBox](https://create.roblox.com/docs/reference/engine/classes/SelectionBox).

A selection box draws a 3D outline and a face on each side of its `Adornee`. It has to be under `Workspace`, or somewhere GUI objects render. It does not take clicks. For a mesh or other non-primitive shape, use Highlight.

`Adornee` is any `Instance`. `LineThickness` is in studs, and `0` hides the outline. `Color3` and `Transparency` are the outline. `SurfaceColor3` and `SurfaceTransparency` are the faces. Face transparency defaults to `1`, so the faces start invisible.

`SurfaceColor` is a deprecated `BrickColor` stand-in for `SurfaceColor3`, and it does not save.

## Links
[[SelectionSphere]] · Highlight · [[BoxHandleAdornment]] · [[Building and Physics]]
