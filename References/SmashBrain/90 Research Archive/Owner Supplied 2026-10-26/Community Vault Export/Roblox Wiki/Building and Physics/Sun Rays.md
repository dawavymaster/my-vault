> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sun Rays

> [!success] Checked 2026-10-22
> Source: [SunRaysEffect](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect). The page publishes no default for `Intensity` or `Spread`, and no ray count.

`SunRaysEffect` draws a halo of light around the sun. World objects between `Workspace.CurrentCamera` and the sun shape that halo. It works only while `Enabled` and while parented to `Lighting` or `CurrentCamera`. It may not render on low-end devices. The page publishes no ray count.

- `Intensity` is the opacity of the rays. Values closer to `0` are less visible. Values closer to `1` are more visible. The page does not publish a default or a numeric range. It is `ReadWrite`, security `None`, and it loads and saves.
- `Spread` is how wide the rays spread across the sky. The page says the value should be between `0` and `1`. Values outside that range have undefined behavior. The page does not publish a default. It is `ReadWrite`, security `None`, and it loads and saves.

No two sentences on these properties disagree. Shadow settings stay on [[Lighting Shadows]].

## Links

[[Lighting Shadows]] · [[Current Camera]] · [[Lighting Clock]] · [[Post-Processing Effects]] · [[Building and Physics]]
