> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Performance

UI can cost real frame time and memory on low-end phones; the usual culprits are too many GuiObjects, live 3D previews, CanvasGroups and per-frame updates.

- **Instance count:** thousands of frames (big inventories, many billboards) slow layout and rendering. Recycle a pool of rows in scrolling lists instead of one per item.
- **Hide whole layers:** set `ScreenGui.Enabled = false` for closed menus rather than leaving them Visible off-screen.
- **CanvasGroup cost:** each one is a render texture sized to its screen area; use them for fades and rounded clips only.
- **ViewportFrame cost:** live 3D per card adds up fast; use static icons in grids and one viewport for the selected item.
- **BillboardGui / SurfaceGui:** set `MaxDistance`, avoid AlwaysOnTop crowds, cap per-player tags.
- **Updates:** do not set properties every frame if the value has not changed; event-driven updates beat RunService loops. Many simultaneous tweens also cost CPU.
- **Profiling:** use the [[MicroProfiler]] and the Stats/Developer Console memory view (GUI category) on a real phone.
- **Gotchas:** [[TextScaled]] recomputes on every resize; huge counts of scaled labels inside auto-sized containers can thrash layout.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · CanvasGroup · ViewportFrame · [[ScrollingFrame and AutomaticCanvasSize]] · [[MicroProfiler]] · RunService · BillboardGui
