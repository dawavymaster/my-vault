> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Camera Focus

> [!success] Checked 2026-10-22
> [Camera.Focus](https://create.roblox.com/docs/reference/engine/classes/Camera#Focus).

`Focus` is a `CFrame`. The dump is `ReadWrite`. Read and write security are both `None`. It can load and it can save. Thread safety is `ReadSafe`.

The property tells the engine which area in 3D space to prioritize for graphical work such as updating lighting. A `PointLight` far from that point may not render. The page says `Focus` has no bearing on the camera's position or orientation.

A script can write it. The description does not say that write is discarded, and it does not say one write stays in place. The same section names `RunService:BindToRenderStep` at `RenderPriority.Camera` as the way to write `Focus` when the default scripts are not updating it. Those cases stay on [[Camera Subject]].

The lowercase `focus` is deprecated. Its dump says it can load and it does not save. The deprecation line says to use `Focus`.

## Links
[[Camera Subject]] · [[Current Camera]] · Camera · [[Camera Type]] · RunService · [[Building and Physics]]
