> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Scrolling Elastic

> [!success] Checked 2026-10-22
> [ScrollingFrame](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame). Enum items: [ElasticBehavior](https://create.roblox.com/docs/reference/engine/enums/ElasticBehavior), [ScrollingDirection](https://create.roblox.com/docs/reference/engine/enums/ScrollingDirection).

`ElasticBehavior` decides if and when elastic scrolling is allowed on touch-enabled devices. It defaults to `WhenScrollable` and it saves.

- `WhenScrollable` is elastic when there is content to scroll to.
- `Always` is elastic even when there is no content to scroll to.
- `Never` is never elastic, and the canvas does not scroll past its bounds.

`ScrollBarThickness` is the scrollbar thickness in pixels for both axes. `0` renders no scroll bars. It saves. The page does not publish a default.

`ScrollingDirection` is which axes can scroll. A direction that is off does not show that scrollbar. It defaults to `XY` and it saves.

- `X` scrolls only on X.
- `Y` scrolls only on Y.
- `XY` scrolls on both.

The class page names the two defaults and does not list the other enum items. Those names and meanings are on the enum pages.

## Links
[[UI and Interface]] · [[ScrollingFrame and AutomaticCanvasSize]]
