> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Cast Shadow

> [!success] Released
> Checked 2026-10-22. [BasePart.CastShadow](https://create.roblox.com/docs/reference/engine/classes/BasePart#CastShadow).

`CastShadow` is a boolean. It determines whether a part casts a shadow. It is `ReadWrite`, security `None`, and thread safety `ReadSafe`. A script can read and write it. It loads and saves. The page does not publish a default.

Disabling it on a part can cause visual artifacts on the shadows cast upon that part. The page says the property is not designed for performance enhancement. In a complex scene, disabling it on some parts can still improve performance. Because of those artifacts, the page recommends leaving it enabled on all parts in most situations.

The page does not say whether a fully transparent part still casts a shadow. Lighting shadow settings stay on [[Lighting Shadows]]. Part visibility stays on [[Part Transparency]].

## Links
[[Lighting Shadows]] · [[Part Transparency]] · [[Building and Physics]]
