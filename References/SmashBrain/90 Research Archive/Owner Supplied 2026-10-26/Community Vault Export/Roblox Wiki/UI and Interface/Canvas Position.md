> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Canvas Position

> [!warning] Checked 2026-10-22
> [ScrollingFrame](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame) — `CanvasPosition` and `AbsoluteCanvasSize`.

`CanvasPosition` is a `Vector2`. It is the current positional offset of the canvas inside the frame, in pixels, and it sets the scroll bar positions. A script can write it. The dump is ReadWrite, write security is None, and it can load and save. The page publishes no default. The same description says this property does nothing if the scroll bars are not visible.

`AbsoluteCanvasSize` is a `Vector2`. It is the size of the scrollable area, in offsets. The page publishes no default. How that size relates to a leftover `CanvasSize` stays on [[ScrollingFrame and AutomaticCanvasSize]]. Elastic behavior, scrollbar thickness, and scrolling direction stay on [[Scrolling Elastic]].

The dump says `AbsoluteCanvasSize` is ReadWrite with write security None. It can save and it cannot load. Thread safety is Unsafe. The description says the property is set to that size. It does not say a script write is kept, and it does not call the property read-only. `CanvasPosition` is ReadSafe.

## Links
[[UI and Interface]] · [[Scrolling Elastic]] · [[ScrollingFrame and AutomaticCanvasSize]]
