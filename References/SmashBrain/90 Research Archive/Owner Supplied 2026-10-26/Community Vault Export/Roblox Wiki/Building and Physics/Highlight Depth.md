> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Highlight Depth

> [!success] Released
> Checked 2026-10-22. [Highlight.DepthMode](https://create.roblox.com/docs/reference/engine/classes/Highlight#DepthMode) and [HighlightDepthMode](https://create.roblox.com/docs/reference/engine/enums/HighlightDepthMode).

`DepthMode` controls whether a `Highlight` draws when other objects sit between the camera and the highlighted object. The property saves. The page does not publish a default. The client slot limit stays on Highlight.

- `AlwaysOnTop` (0) draws the highlight even when objects are between the camera and the highlighted object. A part behind a wall still shows its highlight.
- `Occluded` (1) hides the highlight when objects are between the camera and the highlighted object. A part behind a wall does not show its highlight. The viewer sees it only when nothing blocks the camera's view of that object.

The enum and the property page describe the same two results. Neither sentence names a transparency value.

## Links
Highlight · [[Building and Physics]]
