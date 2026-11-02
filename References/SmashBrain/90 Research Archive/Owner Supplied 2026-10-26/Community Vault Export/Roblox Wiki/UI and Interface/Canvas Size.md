> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Canvas Size

> [!warning] Checked 2026-10-22
> [ScrollingFrame.CanvasSize](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame) — the scrollable area.

`CanvasSize` is a `UDim2`. It determines the size of the scrollable area. A script can write it. The dump is ReadWrite, write security is None, and it can load and save. Thread safety is ReadSafe. The page publishes no default and no pixel cap.

The same page points at `AutomaticCanvasSize` as an adaptive alternative based on the size of the children. It does not say that turning automatic sizing on clears or replaces a script write to `CanvasSize`. How a leftover `CanvasSize` is used stays on [[ScrollingFrame and AutomaticCanvasSize]]. `CanvasPosition` and `AbsoluteCanvasSize` stay on [[Canvas Position]].

Left flagged: this property says it determines the size of the scrollable area. `AbsoluteCanvasSize` on the same page is also described as that size. The page does not say those two sizes are the same value.

## Links
[[UI and Interface]] · [[Canvas Position]] · [[ScrollingFrame and AutomaticCanvasSize]]
