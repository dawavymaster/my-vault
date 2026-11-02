> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Highlight

> [!success] Released
> Checked 2026-10-22. [Highlighting objects](https://create.roblox.com/docs/effects/highlighting).

A `Highlight` draws an outline and a fill on a `Model` or `BasePart`. Parent it to the object, or park it somewhere else and set `Adornee`. The default look is a white outline and a red fill.

| Property | Range |
|---|---|
| `OutlineColor`, `FillColor` | `Color3` |
| `OutlineTransparency`, `FillTransparency` | 0 opaque to 1 invisible |
| `DepthMode` | `AlwaysOnTop` draws through walls. `Occluded` hides the highlight when something is in front. |
| `Enabled` | Toggles the draw. Cheap. |

The client shows at most **255** Highlights at once. Extras are ignored with no error. A disabled Highlight still occupies one of those 255 slots. Delete it when you are done with it forever.

- Do not parent a highlighted object under another highlighted object. Draw order breaks.
- Creating or destroying a Highlight rebuilds geometry and can spike. Recolor or toggle `Enabled` on one you already have.
- The first visible Highlight costs the most (up to about 1 ms of GPU time on mobile). More of them are cheaper than the first.
- On mobile, a highlight that covers more of the screen costs more. Other platforms do not care about coverage.
- A highlight that is disabled, fully transparent, or off screen costs nothing while it is invisible. It still holds its slot if the instance exists.

Use one pooled Highlight for "the thing you are looking at" instead of a Highlight on every egg.

## Links
[[DragDetector]] · BillboardGui · [[Part Count Performance]] · [[Building and Physics]]
